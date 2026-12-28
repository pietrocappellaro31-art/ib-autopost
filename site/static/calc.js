/* The three calculators. The same formulas are in site/calc.py, and qa.py compares both for every slider position. Nothing is sent anywhere. */
(function () {
  "use strict";
  var M = "\u2212", SPEC = window.__calcSpec = {}, E0 = 100, RATE = .10, TAX = .25, DA = 20, NET = 236, SHARES = 100;
  function r(x, d) { var m = Math.pow(10, d || 0), v = Math.floor(Math.abs(x) * m + .5 + 1e-7) / m; return x < 0 && v ? -v : v; }
  function usd(x, d, sign) { var v = r(x, d), a = Math.abs(v).toFixed(d).replace(/\B(?=(\d{3})+(?!\d))/, ","); return (v < 0 ? M : sign && v > 0 ? "+" : "") + "$" + a; }
  function cents(x) { return usd(x, Math.abs(r(x, 2) - r(x, 0)) < 1e-9 ? 0 : 2, true); }
  function pct(x, d) { var v = r(x, d); return (v < 0 ? M : "") + Math.abs(v).toFixed(d) + "%"; }
  function mil(x, sign) { return usd(x, 0, sign) + "m"; }

  function dcf(v) {
    var w = v.w / 100, g = v.g / 100, fc = [], pv = [], k, ev = 0, ptv;
    for (k = 0; k < 5; k++) { fc.push(v.f + v.a * k); pv.push(fc[k] / Math.pow(1 + w, k + 1)); ev += pv[k]; }
    ptv = fc[4] * (1 + g) / (w - g) / Math.pow(1 + w, 5); ev += ptv;
    return { pv: pv.concat(ptv), ev: ev, eq: ev - NET, px: (ev - NET) / SHARES, share: ptv / ev * 100 };
  }
  function lbo(v) {
    var ev = v.i * E0, debt = v.d * E0, d0 = debt, eq = ev - debt, e = E0, short = false, k, pre, cash;
    for (k = 0; k < v.y; k++) { e += v.e; pre = e - DA - d0 * RATE; cash = pre - Math.max(pre, 0) * TAX; if (cash < -1e-9) short = true; debt -= cash; }
    var out = e * v.o, left = out - debt, gone = left <= 0, moic = gone ? 0 : left / eq;
    return { ev: ev, d0: d0, eq: eq, ebitda: e, d1: debt, left: left, gone: gone, short: short, moic: moic, irr: gone ? -100 : (Math.pow(moic, 1 / v.y) - 1) * 100, at: [(e - E0) * v.i, (v.o - v.i) * e, d0 - debt] };
  }
  /* rows are [name, times the amount, times the amount and the tax rate] */
  var EV = {
    dep: [[["Depreciation", -1, 0], ["Tax", 0, 1]], [["Depreciation, added back", 1, 0]], [["Cash", 0, 1], ["PP&E", -1, 0]], []],
    sale: [[["Revenue", 1, 0], ["Tax", 0, -1]], [["Receivables", -1, 0]], [["Cash", 0, -1], ["Receivables", 1, 0]], []],
    acc: [[["Expense", -1, 0], ["Tax", 0, 1]], [["Accrued expenses", 1, 0]], [["Cash", 0, 1]], [["Accrued expenses", 1, 0]]],
    inv: [[], [["Inventory", -1, 0]], [["Cash", -1, 0], ["Inventory", 1, 0]], []],
    eq: [[], [["Capital expenditure", -1, 0]], [["Cash", -1, 0], ["PP&E", 1, 0]], []],
    debt: [[], [["Debt raised", 1, 0]], [["Cash", 1, 0]], [["Debt", 1, 0]]],
    adv: [[], [["Deferred revenue", 1, 0]], [["Cash", 1, 0]], [["Deferred revenue", 1, 0]]],
    div: [[], [["Dividend paid", -1, 0]], [["Cash", -1, 0]], []]
  };
  var WHY = {
    dep: "Depreciation lowers profit, but nobody pays it in cash. What you do save is tax, so cash goes up.",
    sale: "The profit is booked today and taxed today, but the customer has not paid. Profit goes up while cash goes down.",
    acc: "The cost lowers profit now, and the money leaves later. Until then the company owes it, and keeps the tax saving.",
    inv: "Cash turns into goods on a shelf. There is no profit or loss until the goods are sold.",
    eq: "On the day it buys, cash turns into a machine. The cost reaches profit later, a little each year, as depreciation.",
    debt: "Borrowed money is not income. Cash and debt go up together, and only the interest will reach profit.",
    adv: "The cash is in, but the work is not done, so it is not revenue yet. The company owes the customer a service.",
    div: "A dividend is a payment to the owners, not a cost of doing business. It skips the income statement and comes out of retained earnings."
  };
  function sum(l) { return l.reduce(function (a, x) { return a + x[1]; }, 0); }
  function st(ev, m, t) {
    var L = EV[ev].map(function (l) { return l.map(function (x) { return [x[0], x[1] * m + x[2] * m * t / 100]; }); }), ni = sum(L[0]);
    var cf = [["Net income", ni]].concat(L[1]), re = ni - (ev === "div" ? m : 0), li = L[3].concat([["Retained earnings", re]]);
    return { inc: L[0], ni: ni, cf: cf, cash: sum(cf), as: L[2], li: li, ta: sum(L[2]), tl: sum(li) };
  }
  SPEC.dcf = function (v) { var m = dcf(v); return [usd(m.px, 2), mil(m.ev), mil(m.eq), pct(m.share, 0)].concat(m.pv.map(function (x) { return usd(x, 0); })); };
  SPEC.lbo = function (v) { var m = lbo(v); return [pct(m.irr, 1), r(m.moic, 1).toFixed(1) + "x", mil(m.d0), mil(m.eq), mil(Math.max(m.d1, 0)), mil(Math.max(m.left, 0))].concat(m.at.map(function (x) { return mil(x, true); })); };
  SPEC.st = function (e, m, t) { var x = st(e, m, t), f = function (y) { return y[0] + " " + cents(y[1]); }; return [cents(x.ni), cents(x.cash)].concat(x.inc.map(f), x.cf.map(f), x.as.map(f), x.li.map(f), [cents(x.ta), cents(x.tl)]); };

  function unit(v, u) {
    if (u === "%") return v + "%";
    if (u === "x") return v.toFixed(1) + "x";
    if (u === "y") return v + " years";
    if (u === "$") return "$" + v;
    return (v < 0 ? M : u === "+m" && v > 0 ? "+" : "") + "$" + Math.abs(v) + "m";
  }

  /* ---------- the reason, in words. k is the slider that moved last, up says which way it is from where it started ---------- */
  var REASON = {
    dcf: {
      f: ["Every bar grows, but the debt stays the same. So the shareholders gain more than the business does.", "Every bar shrinks, but the debt stays the same. So the shareholders lose more than the business does."],
      a: ["Later years bring in more, and the value after year five is built on year five.", "Later years bring in less, and the value after year five is built on year five."],
      w: ["Investors ask for more, so money that comes later is worth less today. The last bar is furthest away, so it shrinks most.", "Investors ask for less, so money that comes later is worth more today. The last bar is furthest away, so it grows most."],
      g: ["Only the last bar moves, because this growth starts after year five. It repeats forever, so half a point matters.", "Only the last bar moves, because this growth starts after year five. It repeats forever, so half a point matters."]
    },
    lbo: {
      i: ["The fund pays more for the same company. The debt is the same, so all of the extra comes out of its own pocket.", "The fund pays less for the same company, so it puts in less of its own money."],
      d: ["The fund puts in less of its own money for the same company, so a gain is large next to it. A loss would be too.", "The fund puts in more of its own money for the same company. Safer, but the gain is spread over more."],
      e: ["Bigger profits sell for more, and they also bring in more cash to pay down debt.", "Smaller profits sell for less, and they leave less cash to pay down debt."],
      o: ["The next buyer pays more for each dollar of profit. The fund cannot count on that, so interviewers like to see it left flat.", "The next buyer pays less for each dollar of profit, and the debt still has to be paid first."],
      y: ["More years means more debt paid down and more money back. But the money is tied up for longer, so the return a year can still fall.", "Fewer years means less debt paid down and less money back. But it comes sooner, which helps the return a year."]
    }
  };
  function base(inputs) { var b = {}; inputs.forEach(function (i) { b[i.getAttribute("data-k")] = +i.defaultValue; }); return b; }
  function set(el, t) { if (el && el.textContent !== t) el.textContent = t; }

  Array.prototype.forEach.call(document.querySelectorAll("[data-calc]"), function (box) {
    var kind = box.getAttribute("data-calc"), $$ = function (s) { return Array.prototype.slice.call(box.querySelectorAll(s)); }, $ = function (s) { return box.querySelector(s); };
    var ins = $$("input[type=range]"), b0 = base(ins), last = null, outs = $$("[data-o]");
    function vals() { var v = {}; ins.forEach(function (i) { v[i.getAttribute("data-k")] = +i.value; }); return v; }
    function paintInputs() {
      ins.forEach(function (i) {
        var t = unit(+i.value, i.getAttribute("data-u"));
        i.style.setProperty("--p", ((i.value - i.min) / (i.max - i.min) * 100).toFixed(1) + "%");
        i.setAttribute("aria-valuetext", t); set(i.parentNode.querySelector("output"), t);
      });
    }
    function print(l) { outs.forEach(function (o) { set(o, l[+o.getAttribute("data-o")]); }); }
    /* the last slider on its own, against the starting point, so the reader sees what that one number does */
    function why(v, price) {
      if (last === null || v[last] === b0[last]) {
        var moved = Object.keys(v).some(function (k) { return v[k] !== b0[k]; });
        return moved ? "That one is back where it started. The others are still moved." : "Everything is back where it started: " + price(b0) + ".";
      }
      var one = {}, name = $('[data-k="' + last + '"]').parentNode.querySelector("label").textContent, i = $('[data-k="' + last + '"]'), u = i.getAttribute("data-u");
      Object.keys(b0).forEach(function (k) { one[k] = k === last ? v[k] : b0[k]; });
      return name + " from " + unit(b0[last], u) + " to " + unit(v[last], u) + ", on its own, moves " + (kind === "dcf" ? "a share" : "the return a year") + " from " + price(b0) + " to " + price(one) + ". " + REASON[kind][last][v[last] > b0[last] ? 0 : 1];
    }
    function rows(name, l, t, n) {
      var ul = $('[data-l="' + name + '"]'); ul.textContent = "";
      l.concat(t ? [[t, n, 1]] : []).forEach(function (x) { var li = document.createElement("li"), s = document.createElement("span"), b = document.createElement("b"); s.textContent = x[0]; b.textContent = cents(x[1]); if (x[2]) li.className = "is-t"; li.appendChild(s); li.appendChild(b); ul.appendChild(li); });
    }
    function draw() {
      var v = vals(), m, top;
      paintInputs();
      if (kind === "dcf") {
        m = dcf(v); var l = SPEC.dcf(v); print(l); top = Math.max.apply(null, m.pv);
        $$("[data-cols] li").forEach(function (c, i) { set(c.querySelector("b"), l[4 + i]); c.querySelector("i").style.height = (m.pv[i] / top * 100).toFixed(1) + "%"; });
        set($("[data-w]"), why(v, function (x) { return usd(dcf(x).px, 2); }));
      } else if (kind === "lbo") {
        m = lbo(v); print(SPEC.lbo(v)); var d1 = Math.max(m.d1, 0), e1 = Math.max(m.left, 0), at = m.at.map(Math.abs), mx = Math.max.apply(null, at.concat(1));
        top = Math.max(m.ev, d1 + e1);
        [m.d0, m.eq, d1, e1].forEach(function (x, i) { $('[data-b="' + i + '"]').style.width = (x / top * 100).toFixed(1) + "%"; });
        $$("[data-a]").forEach(function (a, i) { a.style.width = (at[i] / mx * 100).toFixed(1) + "%"; a.className = m.at[i] < 0 ? "is-n" : ""; });
        var t = why(v, function (x) { return pct(lbo(x).irr, 1); });
        if (m.gone) t = "The company is sold for less than it owes. The lenders are paid first, so nothing is left for the fund. This is the risk that comes with the debt.";
        else if (m.short) t += " In at least one year the cash did not cover the interest, so the debt grew.";
        set($("[data-w]"), t);
      } else {
        var r1 = $("input[type=radio]:checked"), e = r1.value; m = st(e, v.m, v.t);
        rows("inc", m.inc, "Net income", m.ni); rows("cf", m.cf, "Change in cash", m.cash); rows("as", m.as, "Assets", m.ta); rows("li", m.li, "Liabilities and equity", m.tl);
        set($("[data-w]"), WHY[e] + (m.inc.length ? "" : " The tax rate changes nothing here, because there is no profit effect."));
        var to = $("[data-q]"); to.setAttribute("href", to.getAttribute("href").replace(/questions\/[^\/]+\//, "questions/" + r1.getAttribute("data-h") + "/"));
      }
    }
    box.addEventListener("input", function (e) { if (e.target.type === "range") last = e.target.getAttribute("data-k"); draw(); });
    $$("[data-reset]").forEach(function (b) { b.addEventListener("click", function () { ins.forEach(function (i) { i.value = i.defaultValue; }); last = null; draw(); }); });
    $$("[data-set]").forEach(function (b) {
      b.addEventListener("click", function () {
        var to = {}; b.getAttribute("data-set").split(";").forEach(function (p) { p = p.split("="); to[p[0]] = p[1]; last = p[0]; });
        ins.forEach(function (i) { var k = i.getAttribute("data-k"); i.value = k in to ? to[k] : i.defaultValue; });
        draw();
        var w = $("[data-why]"), q = w.getBoundingClientRect();
        if (q.top < 0 || q.bottom > innerHeight) w.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      });
    });
    if (kind === "st" || ins.some(function (i) { return i.value !== i.defaultValue; })) draw(); else paintInputs();  /* a browser can keep old positions on reload */
  });
})();
