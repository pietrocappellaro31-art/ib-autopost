/* Investment Banking Interviews: motion and interface engine (W1, 12 Dec 2026). Plain JS, no library.
   Every effect is an enhancement: the page reads and every form posts without this file. */
(function () {
  "use strict";
  var d = document, html = d.documentElement, w = window;
  w.__ib = 1;
  var RM = w.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var FINE = w.matchMedia("(hover: hover) and (pointer: fine)").matches;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var IO = "IntersectionObserver" in w;

  /* ---------- header: solid after 8px, hides on scroll down, returns on scroll up ---------- */
  var hdr = $(".hdr"), sticky = $(".sticky"), lastY = w.scrollY, menuOpen = false, blockers = 0, ticking = false, fast = { t: 0, y: w.scrollY, on: false };
  function onScroll() {
    ticking = false;
    var y = w.scrollY, dy = y - lastY, now = Date.now();
    /* in a fast scroll the page already moves a lot: what comes into view then appears finished, with no motion of its own */
    if (now - fast.t > 90) { fast.on = Math.abs(y - fast.y) / (now - fast.t) > 0.9; fast.t = now; fast.y = y; d.documentElement.classList.toggle("is-fast", fast.on); clearTimeout(fast.id); fast.id = setTimeout(function () { fast.on = false; d.documentElement.classList.remove("is-fast"); }, 260); }
    if (hdr) {
      hdr.classList.toggle("is-solid", y > 8);
      if (!menuOpen && !hdr.contains(d.activeElement)) {
        if (dy > 6 && y > 260) hdr.classList.add("is-hidden");
        else if (dy < -6 || y < 260) hdr.classList.remove("is-hidden");
      }
    }
    if (sticky) sticky.classList.toggle("is-on", y > w.innerHeight * 0.55 && blockers === 0 && !menuOpen);
    if (Math.abs(dy) > 6) lastY = y;
  }
  w.addEventListener("scroll", function () { if (!ticking) { ticking = true; w.requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* the sticky CTA steps aside while a sign-up form or the closing band is on screen */
  if (sticky && IO) {
    var seen = new Set();
    var so = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) seen.add(e.target); else seen.delete(e.target); });
      blockers = seen.size; onScroll();
    });
    $$("form.sub, .cta-band, footer.ftr, .bd").forEach(function (el) { so.observe(el); });
  }

  /* ---------- menu ---------- */
  var menu = $("#menu"), mbtn = $(".menu-btn");
  function setMenu(open) {
    if (!menu) return;
    menuOpen = open;
    menu.classList.toggle("is-open", open);
    menu.setAttribute("aria-hidden", open ? "false" : "true");
    if (mbtn) mbtn.setAttribute("aria-expanded", open ? "true" : "false");
    html.style.overflow = open ? "hidden" : "";
    if (open) { var f = $(".menu__links a", menu); if (f) f.focus({ preventScroll: true }); }
    else if (mbtn) mbtn.focus({ preventScroll: true });
    onScroll();
  }
  if (menu) {
    menu.setAttribute("aria-hidden", "true");
    if (location.hash === "#menu") history.replaceState(null, "", location.pathname + location.search);
    if (mbtn) mbtn.addEventListener("click", function (e) { e.preventDefault(); setMenu(!menuOpen); });
    $$(".menu__close", menu).forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); setMenu(false); }); });
    $$(".menu__links a, .menu__foot a", menu).forEach(function (a) { a.addEventListener("click", function () { menuOpen = false; html.style.overflow = ""; }); });
    d.addEventListener("keydown", function (e) {
      if (!menuOpen) return;
      if (e.key === "Escape") setMenu(false);
      if (e.key === "Tab") { /* keep focus inside the open menu */
        var f = $$("a, button, input", menu).filter(function (x) { return x.offsetParent !== null; });
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* ---------- reveals: opt-in [data-reveal], plus a sensible default for page sections ---------- */
  var AUTO = "main section > .wrap > *, main .grid > *, main .stats > *, main .two > * > *, main .toc li, main .day, main .ix li, footer .ftr__cols > *";
  $$(AUTO).forEach(function (el) {
    if (el.closest("[data-noreveal]") || el.hasAttribute("data-split") || el.matches(".grid, .stats, .two, .toc, .ix, .marquee, script")) return;
    if (!el.hasAttribute("data-reveal")) el.setAttribute("data-reveal", "");
  });
  /* stagger siblings inside grids and lists */
  $$("main .grid, main .stats, main .toc, main .ix, .ftr__cols").forEach(function (g) {
    var i = 0;
    Array.prototype.forEach.call(g.children, function (c) { if (c.hasAttribute("data-reveal")) c.style.setProperty("--d", Math.min(i++, 6) * 90 + "ms"); });
  });

  /* ---------- split-line headlines: words rise line by line, <em> kept ---------- */
  function splitWords(node) {
    Array.prototype.slice.call(node.childNodes).forEach(function (n) {
      if (n.nodeType === 3) {
        var parts = n.textContent.split(/(\s+)/), frag = d.createDocumentFragment();
        parts.forEach(function (p) {
          if (!p) return;
          if (/^\s+$/.test(p)) { frag.appendChild(d.createTextNode(" ")); return; }
          var o = d.createElement("span"), i = d.createElement("span");
          o.className = "w"; i.textContent = p; o.appendChild(i); frag.appendChild(o);
        });
        n.parentNode.replaceChild(frag, n);
      } else if (n.nodeType === 1 && n.tagName !== "BR") {
        splitWords(n);
      }
    });
  }
  function lineDelays(el) {
    var base = parseInt(el.getAttribute("data-split") || "0", 10) || 0, tops = [], words = $$(".w", el);
    words.forEach(function (wd) {
      var t = Math.round(wd.offsetTop), li = tops.indexOf(t);
      if (li < 0) { tops.push(t); li = tops.length - 1; }
      wd.firstChild.style.setProperty("--d", base + li * 110 + "ms");
    });
  }
  var splits = RM ? [] : $$("[data-split]");
  splits.forEach(function (el) {
    el.setAttribute("aria-label", el.textContent.replace(/\s+/g, " ").trim());
    splitWords(el);
    $$(".w", el).forEach(function (x) { x.setAttribute("aria-hidden", "true"); });
    lineDelays(el);
    el.classList.add("is-split");
  });
  if (splits.length) {
    var rt;
    w.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(function () { splits.forEach(lineDelays); }, 150); });
  }

  /* ---------- count-ups: real number in the HTML, animated from zero when seen ---------- */
  function fmt(v, el) {
    var dec = parseInt(el.getAttribute("data-dec") || "0", 10);
    return (el.getAttribute("data-prefix") || "") + v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }) + (el.getAttribute("data-suffix") || "");
  }
  function countUp(el) {
    var to = parseFloat(el.getAttribute("data-count")), t0 = null, dur = 1700;
    function step(t) {
      if (t0 === null) t0 = t;
      var p = Math.min((t - t0) / dur, 1), e = p === 1 ? 1 : 1 - Math.pow(2, -10 * p);
      el.textContent = fmt(to * e, el);
      if (p < 1) w.requestAnimationFrame(step);
    }
    w.requestAnimationFrame(step);
  }
  /* a score that counts up once, for the quiz and practice mode. The heading always ends on the real text */
  w.__tick = function (el, to, tail) {
    if (RM || to < 2 || d.hidden) { el.textContent = to + tail; return; }
    var i = 0; el.textContent = i + tail;
    (function next() { if (i < to) { el.textContent = ++i + tail; setTimeout(next, 90); } })();
  };
  var counts = $$("[data-count]");
  counts.forEach(function (el) { el.style.minWidth = fmt(parseFloat(el.getAttribute("data-count")), el).length * 0.56 + "em"; });

  /* ---------- one observer drives reveals, splits and counts ---------- */
  var targets = $$("[data-reveal], [data-split], [data-count]");
  if (RM || !IO) {
    targets.forEach(function (el) { el.classList.add("is-in"); });
  } else {
    counts.forEach(function (el) { el.textContent = fmt(0, el); });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        /* tall blocks (a long list) never show 8% of themselves at once: a quarter screen of them is enough */
        if (!e.isIntersecting || (e.intersectionRatio < 0.08 && e.intersectionRect.height < w.innerHeight * 0.25)) return;
        var el = e.target;
        el.classList.add("is-in");
        if (el.hasAttribute("data-count")) countUp(el);
        io.unobserve(el);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: [0, 0.02, 0.05, 0.08] });
    targets.forEach(function (el) { io.observe(el); });
  }

  /* ---------- "Stop animations": one switch for the whole site, kept in this browser only ---------- */
  (function () {
    var own = false, set = $$("[data-still]");
    try { own = !!localStorage.getItem("ibi-still"); } catch (e) { return; }
    if (RM && !own) return; /* the device already asks for less motion, and every page obeys it */
    set.forEach(function (b) {
      b.hidden = false; b.textContent = own ? "Turn animations on" : "Stop animations";
      b.addEventListener("click", function () {
        try { if (own) localStorage.removeItem("ibi-still"); else localStorage.setItem("ibi-still", "1"); } catch (e) { return; }
        w.location.reload();
      });
    });
  })();

  /* ---------- scroll progress fallback where CSS scroll timelines are missing ---------- */
  var prog = $(".progress");
  if (prog && !(w.CSS && CSS.supports && CSS.supports("animation-timeline: scroll()"))) {
    var pp = false;
    var setP = function () { pp = false; var h = d.documentElement.scrollHeight - w.innerHeight; prog.style.transform = "scaleX(" + (h > 0 ? Math.min(w.scrollY / h, 1) : 0) + ")"; };
    w.addEventListener("scroll", function () { if (!pp) { pp = true; w.requestAnimationFrame(setP); } }, { passive: true });
    setP();
  }

  /* ---------- home: the deal room (an illustrative DCF answer assembles itself; final state is in the HTML) ---------- */
  var scene = $("[data-scene]");
  if (scene) (function () {
    var cols = $$(".wf__c", scene), steps = $$(".deal__steps li", scene), typeEl = $(".deal__type span", scene),
      q = $(".deal__type", scene).getAttribute("data-type"), px = $(".deal__px", scene), rep = $(".deal__replay", scene),
      S = parseFloat(scene.getAttribute("data-scale")), timers = [], frames = [];
    var Y = cols.slice(0, 5), TV = cols[5], EV = cols[6], DEBT = cols[7], EQ = cols[8];
    function num(c, k) { return parseFloat(c.getAttribute("data-" + k)); }
    function pct(v) { return (v / S * 100).toFixed(2); }
    function set(c, base, h, delay) {
      var b = $(".bar", c); b.style.setProperty("--d", (delay || 0) + "ms"); b.style.setProperty("--b", pct(base)); b.style.setProperty("--h", pct(h));
    }
    function lab(c, v) { $(".v", c).textContent = (c.hasAttribute("data-minus") ? "-" : "") + Math.round(v).toLocaleString("en-US"); }
    function at(ms, fn) { timers.push(setTimeout(fn, ms)); }
    function tween(from, to, dur, delay, draw) {
      at(delay || 0, function () {
        var t0 = null;
        function f(t) { if (t0 === null) t0 = t; var p = Math.min((t - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3); draw(from + (to - from) * e); if (p < 1) frames.push(w.requestAnimationFrame(f)); }
        frames.push(w.requestAnimationFrame(f));
      });
    }
    function grow(c, from, to, dur, delay) { at(delay || 0, function () { $(".v", c).style.opacity = 1; }); tween(from, to, dur, delay, function (v) { lab(c, v); }); }
    function step(n) { steps.forEach(function (li, i) { li.classList.toggle("is-on", i === n - 1); li.classList.toggle("is-done", i < n - 1); }); }
    function reset() {
      timers.forEach(clearTimeout); frames.forEach(w.cancelAnimationFrame); timers = []; frames = [];
      scene.classList.add("is-pre"); scene.classList.remove("ph-ghost");
      cols.forEach(function (c) { set(c, 0, 0, 0); $(".v", c).textContent = ""; $(".v", c).style.opacity = 0; });
      set(DEBT, num(EV, "val"), 0, 0);
      step(0); typeEl.textContent = ""; px.textContent = "$0.00"; rep.hidden = true;
    }
    function play() {
      reset();
      var t = 350, i;
      for (i = 0; i < q.length; i++) (function (k) { at(t + k * 46, function () { typeEl.textContent = q.slice(0, k + 1); }); })(i);
      t += q.length * 46 + 550;
      at(t, function () { step(1); Y.forEach(function (c, k) { set(c, 0, num(c, "raw"), k * 90); grow(c, 0, num(c, "raw"), 1100, k * 90); }); });
      t += 2300;
      at(t, function () { step(2); set(TV, 0, num(TV, "raw"), 0); grow(TV, 0, num(TV, "raw"), 1200, 0); });
      t += 2400;
      at(t, function () {
        step(3); scene.classList.add("ph-ghost");
        Y.concat([TV]).forEach(function (c, k) { set(c, 0, num(c, "val"), k * 70); tween(num(c, "raw"), num(c, "val"), 1100, k * 70, function (v) { lab(c, v); }); });
      });
      t += 2800;
      at(t, function () {
        step(4); scene.classList.remove("ph-ghost");
        Y.concat([TV]).forEach(function (c, k) { set(c, num(c, "base"), num(c, "val"), k * 80); });
        set(EV, 0, num(EV, "val"), 700); grow(EV, 0, num(EV, "val"), 1200, 700);
      });
      t += 3000;
      at(t, function () {
        step(5); set(DEBT, num(DEBT, "base"), num(DEBT, "val"), 0); grow(DEBT, 0, num(DEBT, "val"), 900, 0);
        set(EQ, 0, num(EQ, "val"), 500); grow(EQ, 0, num(EQ, "val"), 1100, 500);
      });
      at(t + 900, function () { scene.classList.remove("is-pre"); });
      tween(0, parseFloat(px.getAttribute("data-to")), 1300, t + 900, function (v) { px.textContent = "$" + v.toFixed(2); });
      at(t + 2600, function () { rep.hidden = false; });
    }
    if (RM || !IO) { step(5); return; }
    reset();
    var so2 = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { so2.disconnect(); play(); } }, { threshold: 0.3 });
    so2.observe($(".deal__body", scene));
    rep.addEventListener("click", play);
  })();

  /* ---------- build a DCF in six scrolls (W3): chapters drive the stage, the levers re-run the model.
     The same model and the same strings as site/dcf.py; qa.py checks they agree for every step and lever position. ---------- */
  var bd = $("[data-bd]");
  if (bd) (function () {
    var D = JSON.parse(bd.getAttribute("data-bd")), F = D.fcf, ND = D.nd, SH = D.sh, MINUS = "−", DOT = " · ";
    var cols = $$(".bd__c", bd), Y = cols.slice(0, 5), TV = cols[5], EV = cols[6], DEBT = cols[7], EQ = cols[8];
    var chs = $$(".bd__ch", bd), stageEl = $(".bd__stage", bd), rail = $$("[data-bd-rail] i", bd);
    var fEl = $("[data-bd-f]", bd), lEl = $("[data-bd-l]", bd), vEl = $("[data-bd-v]", bd), nEl = $("[data-bd-n]", bd), axis = $("[data-bd-axis]", bd);
    var inW = $('[data-lever="w"]', bd), inG = $('[data-lever="g"]', bd), sens = $("[data-sens]");
    var st = { s: 0, w: D.w, g: D.g }, shownV = null, vf = 0;
    function fm(x) { return Math.round(x).toLocaleString("en-US"); }
    function pc(x) { return (x * 100).toFixed(1) + "%"; }
    function model(wa, gr) {
      var pv = [], df = [], s = 0, i;
      for (i = 0; i < F.length; i++) { df.push(1 / Math.pow(1 + wa, i + 1)); pv.push(F[i] / Math.pow(1 + wa, i + 1)); }
      for (i = 0; i < pv.length; i++) s += pv[i];
      var tv = F[F.length - 1] * (1 + gr) / (wa - gr), ptv = tv / Math.pow(1 + wa, F.length), ev = s + ptv, eq = ev - ND;
      return { pv: pv, df: df, tv: tv, ptv: ptv, spv: s, ev: ev, eq: eq, px: eq / SH, share: ptv / ev };
    }
    function lines(s, m, wa, gr) {
      var sum = 0; F.forEach(function (x) { sum += x; });
      switch (s) {
        case 1: return ["FCF " + F.join(DOT) + " = " + fm(sum) + " over five years", "Five years of cash flow", "$" + fm(sum) + "m"];
        case 2: return ["TV = " + F[F.length - 1] + " × (1 + " + pc(gr) + ") ÷ (" + pc(wa) + " " + MINUS + " " + pc(gr) + ") = " + fm(m.tv), "Terminal value", "$" + fm(m.tv) + "m"];
        case 3: return ["PV = FCF ÷ (1 + " + pc(wa) + ")^t" + DOT + "TV today = " + fm(m.tv) + " × " + m.df[4].toFixed(3) + " = " + fm(m.ptv), "Terminal value today", "$" + fm(m.ptv) + "m"];
        case 4: return ["EV = " + fm(m.spv) + " + " + fm(m.ptv) + " = " + fm(m.ev) + DOT + "terminal value " + Math.round(m.share * 100) + "% of EV", "Enterprise value", "$" + fm(m.ev) + "m"];
        case 5: return ["Equity = " + fm(m.ev) + " " + MINUS + " " + ND + " = " + fm(m.eq) + DOT + "÷ " + SH + "m shares = $" + m.px.toFixed(2), "Value per share", "$" + m.px.toFixed(2)];
        default: return ["WACC " + pc(wa) + DOT + "g " + pc(gr) + DOT + "EV " + fm(m.ev) + DOT + "equity " + fm(m.eq) + DOT + "TV " + Math.round(m.share * 100) + "% of EV", "Value per share", "$" + m.px.toFixed(2)];
      }
    }
    function bar(c, base, h, S, delay, raw) {
      var b = $(".bar", c), gh = $(".gh", c);
      b.style.setProperty("--d", (delay || 0) + "ms"); b.style.setProperty("--b", (base / S * 100).toFixed(2)); b.style.setProperty("--h", (h / S * 100).toFixed(2));
      if (gh) gh.style.setProperty("--h", ((raw || 0) / S * 100).toFixed(2));
      c.classList.toggle("is-off", !(h > 0));
    }
    function lab(c, v, minus) { $(".v", c).textContent = (minus ? MINUS : "") + fm(v); }
    function setV(txt, instant) {
      var m = /^\$([\d,.]+)(m?)$/.exec(txt), to = m ? parseFloat(m[1].replace(/,/g, "")) : 0, dec = m && !m[2] ? 2 : 0, from = shownV;
      shownV = to; w.cancelAnimationFrame(vf);
      if (instant || RM || from === null || !m) { vEl.textContent = txt; return; }
      var t0 = null;
      (function f(t) {
        if (t0 === null) t0 = t;
        var p = Math.min((t - t0) / 800, 1), e = 1 - Math.pow(1 - p, 3), v = from + (to - from) * e;
        vEl.textContent = p < 1 ? "$" + v.toLocaleString("en-US", { minimumFractionDigits: dec, maximumFractionDigits: dec }) + m[2] : txt;
        if (p < 1) vf = w.requestAnimationFrame(f);
      })(performance.now());
    }
    function render(instant, quick) {
      var s = st.s || 1, live = s === 6, wa = live ? st.w : D.w, gr = live ? st.g : D.g, m = model(wa, gr), i, base = 0;
      var S = s === 1 ? 200 : !live ? D.scale : Math.max(D.scale, Math.ceil(m.ev * 1.12 / 250) * 250);
      if (instant) bd.classList.add("is-instant");
      bd.setAttribute("data-s", s);
      for (i = 0; i < 5; i++) {
        if (s <= 2) { bar(Y[i], 0, F[i], S, i * 70); lab(Y[i], F[i]); }
        else { bar(Y[i], s === 3 ? 0 : base, m.pv[i], S, i * 70, F[i]); lab(Y[i], m.pv[i]); }
        $(".bd__df", Y[i]).textContent = "×" + m.df[i].toFixed(3);
        base += m.pv[i];
      }
      $(".bd__df", TV).textContent = "×" + m.df[4].toFixed(3);
      if (s < 2) bar(TV, 0, 0, S, 0, 0);
      else if (s === 2) { bar(TV, 0, m.tv, S, 380); lab(TV, m.tv); }
      else { bar(TV, s === 3 ? 0 : m.spv, m.ptv, S, 380, m.tv); lab(TV, m.ptv); }
      if (s >= 4) { bar(EV, 0, m.ev, S, live ? 0 : 650); lab(EV, m.ev); } else bar(EV, 0, 0, S, 0);
      if (s >= 5) { bar(DEBT, m.eq, ND, S, live ? 0 : 300); lab(DEBT, ND, true); bar(EQ, 0, m.eq, S, live ? 0 : 750); lab(EQ, m.eq); }
      else { bar(DEBT, m.ev, 0, S, 0); bar(EQ, 0, 0, S, 0); }
      var L = lines(s, m, wa, gr);
      fEl.textContent = L[0]; lEl.textContent = L[1]; setV(L[2], instant || quick);
      nEl.textContent = "0" + s; axis.textContent = S.toLocaleString("en-US");
      rail.forEach(function (r, k) { r.style.setProperty("--on", k < s ? 1 : 0); });
      chs.forEach(function (c, k) { c.classList.toggle("is-on", k === s - 1); });
      if (instant) { void bd.offsetWidth; bd.classList.remove("is-instant"); }
    }
    /* the active chapter is the last card whose top has crossed the reading line */
    var tk = false;
    function pick() {
      tk = false;
      var vh = w.innerHeight, line, s = 1;
      if (w.innerWidth <= 900) { var sb = stageEl.getBoundingClientRect().bottom; line = sb + (vh - sb) * 0.5; } else line = vh * 0.62;
      chs.forEach(function (c, k) { if ($(".bd__card", c).getBoundingClientRect().top <= line) s = k + 1; });
      if (s !== st.s) { st.s = s; render(false); }
    }
    w.addEventListener("scroll", function () { if (!tk) { tk = true; w.requestAnimationFrame(pick); } }, { passive: true });
    w.addEventListener("resize", function () { if (!tk) { tk = true; w.requestAnimationFrame(pick); } });
    /* levers and the sensitivity table share one state */
    function fill(inp) { inp.style.setProperty("--p", ((inp.value - inp.min) / (inp.max - inp.min) * 100) + "%"); }
    function mark() {
      if (!sens) return;
      var kw = String(Math.round(st.w * 1000) / 10), kg = String(Math.round(st.g * 1000) / 10);
      $$("td", sens).forEach(function (td) { var b = $("button", td); td.classList.toggle("is-cur", b.getAttribute("data-w") === kw && b.getAttribute("data-g") === kg); });
      $$("tbody tr", sens).forEach(function (tr) { tr.classList.toggle("is-row", !!$("td.is-cur", tr)); });
      var gi = -1; $$("tbody tr:first-child td", sens).forEach(function (td, k) { if ($("button", td).getAttribute("data-g") === kg) gi = k; });
      $$("thead th", sens).forEach(function (th, k) { th.classList.toggle("is-col", k === gi + 1); });
    }
    function setLevers(wv, gv, drag) {
      st.w = parseFloat(wv) / 100; st.g = parseFloat(gv) / 100;
      [[inW, wv, st.w], [inG, gv, st.g]].forEach(function (x) {
        if (!x[0]) return;
        x[0].value = x[1]; x[0].setAttribute("aria-valuetext", pc(x[2])); fill(x[0]);
        var o = $('[data-o="' + x[0].getAttribute("data-lever") + '"]', bd); if (o) o.textContent = pc(x[2]);
      });
      mark();
      if (st.s === 6 || drag) { st.s = 6; render(false, !!drag); }
    }
    var dt;
    [inW, inG].forEach(function (inp) {
      if (!inp) return;
      fill(inp);
      inp.addEventListener("input", function () { bd.classList.add("is-drag"); clearTimeout(dt); dt = setTimeout(function () { bd.classList.remove("is-drag"); }, 500); setLevers(inW.value, inG.value, true); });
    });
    var rs = $("[data-reset]", bd);
    if (rs) rs.addEventListener("click", function () { setLevers(String(D.w * 100), String(D.g * 100), false); st.s = 6; render(false); });
    if (sens) $$("button", sens).forEach(function (b) { b.addEventListener("click", function () { setLevers(b.getAttribute("data-w"), b.getAttribute("data-g"), false); }); });
    st.s = 1; render(true); mark(); pick();
    w.__bd = { go: function (s) { st.s = s; render(true); }, state: st };
  })();

  /* ---------- funnel book (W4): the guide opens on its preview; a peek once says it can ---------- */
  $$("[data-book]").forEach(function (bk) {
    var obj = bk.parentNode, btn = $("[data-book-btn]", obj);
    function set(open) { bk.classList.remove("is-peek"); bk.classList.toggle("is-open", open); obj.classList.toggle("is-open", open); if (btn) btn.setAttribute("aria-expanded", open ? "true" : "false"); }
    if (btn) { btn.hidden = false; btn.setAttribute("aria-expanded", "false"); btn.addEventListener("click", function () { set(!bk.classList.contains("is-open")); }); }
    bk.addEventListener("click", function () { set(!bk.classList.contains("is-open")); });
    if (!RM) w.setTimeout(function () { if (bk.classList.contains("is-open")) return; bk.classList.add("is-peek"); w.setTimeout(function () { bk.classList.remove("is-peek"); }, 1100); }, 1600);
  });

  /* ---------- W5 preview gallery: counter, arrows, and a lightbox that pages through the same set ---------- */
  var lb, lbImg, lbN, lbSet = [], lbI = 0;
  function lbShow(i) { lbI = (i + lbSet.length) % lbSet.length; lbImg.src = lbSet[lbI].href; lbImg.alt = $("img", lbSet[lbI]).alt; lbN.textContent = ("0" + (lbI + 1)).slice(-2) + " / " + ("0" + lbSet.length).slice(-2); }
  function lbMake() {
    lb = d.createElement("dialog"); lb.className = "lb"; lb.setAttribute("aria-label", "Page preview");
    lb.innerHTML = '<p class="lb__top"><span data-n></span><button type="button" data-x aria-label="Close">&times;</button></p><img alt=""><p class="lb__foot"><button type="button" data-p aria-label="Previous page">&larr;</button><button type="button" data-q aria-label="Next page">&rarr;</button></p>';
    d.body.appendChild(lb); lbImg = $("img", lb); lbN = $("[data-n]", lb);
    $("[data-x]", lb).addEventListener("click", function () { lb.close(); });
    $("[data-p]", lb).addEventListener("click", function () { lbShow(lbI - 1); });
    $("[data-q]", lb).addEventListener("click", function () { lbShow(lbI + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) lb.close(); });
    lb.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") lbShow(lbI - 1); if (e.key === "ArrowRight") lbShow(lbI + 1); });
  }
  $$("[data-gal]").forEach(function (g) {
    var tr = $(".gal__track", g), it = $$(".gal__i", tr), n = $("[data-gal-n]", g);
    function at() { var w = it[0] ? it[0].getBoundingClientRect().width + 16 : 1; return Math.min(it.length - 1, Math.round(tr.scrollLeft / w)); }
    function go(k) { var i = Math.max(0, Math.min(it.length - 1, at() + k)); tr.scrollTo({ left: it[i].offsetLeft - it[0].offsetLeft, behavior: RM ? "auto" : "smooth" }); }
    tr.addEventListener("scroll", function () { if (n) n.textContent = ("0" + (at() + 1)).slice(-2); }, { passive: true });
    var p = $("[data-gal-prev]", g), q = $("[data-gal-next]", g);
    if (p) p.addEventListener("click", function () { go(-1); });
    if (q) q.addEventListener("click", function () { go(1); });
    it.forEach(function (a, i) {
      a.addEventListener("click", function (e) {
        if (!w.HTMLDialogElement) return;
        e.preventDefault(); if (!lb) lbMake(); lbSet = it; lbShow(i); lb.showModal();
      });
    });
  });

  /* ---------- question bank (W6): cover the answer and try first; contents follow the reading; filter the bank ---------- */
  $$("[data-practice]").forEach(function (a) {
    var hide = $("[data-practice-hide]", a), show = $("[data-practice-show]", a);
    if (hide) hide.addEventListener("click", function () { a.classList.add("is-cover"); if (show) show.focus(); });
    if (show) show.addEventListener("click", function () { a.classList.remove("is-cover"); if (hide) hide.focus(); });
  });
  var tocs = $$("[data-toc]");
  if (tocs.length && IO) {
    var tocOn = function (id) { tocs.forEach(function (t) { t.classList.toggle("is-on", t.getAttribute("data-toc") === id); }); };
    var tio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) tocOn(e.target.id); });
    }, { rootMargin: "-35% 0px -60% 0px" });
    tocs.forEach(function (t) { var s = d.getElementById(t.getAttribute("data-toc")); if (s) tio.observe(s); });
  }
  $$("[data-qs]").forEach(function (box) {
    var inp = $("[data-qs-in]", box), out = $("[data-qs-n]", box), none = $("[data-qs-none]"), groups = $$("[data-qg]"), all = $$("[data-qg] li");
    var total = all.length;
    function run() {
      var words = inp.value.toLowerCase().replace(/[^a-z0-9&$%. ]+/g, " ").split(/\s+/).filter(Boolean), n = 0;
      all.forEach(function (li) {
        var t = li.__q || (li.__q = (li.textContent + " " + li.closest("[data-qg]").getAttribute("data-qg")).toLowerCase()), ok = words.every(function (w) { return t.indexOf(w) > -1; });
        li.classList.toggle("is-out", !ok); if (ok) n++;
      });
      groups.forEach(function (g) { g.classList.toggle("is-out", !$("li:not(.is-out)", g)); if (g.tagName === "DETAILS") g.open = words.length > 0 && !g.classList.contains("is-out"); });
      out.textContent = words.length ? n + (n === 1 ? " match" : " matches") : total + " questions";
      if (none) none.hidden = n > 0;
    }
    inp.addEventListener("input", run);
    var toHash = function () { var g = location.hash.length > 1 && d.getElementById(location.hash.slice(1)); if (g && g.matches("details[data-qg]")) { g.open = true; g.scrollIntoView(); } };
    w.addEventListener("hashchange", toHash); toHash();
  });

  /* ---------- forms: post to Kit in the background, then our own thank-you page.
     Anything short of Kit's clear "success" falls back to the normal post, so the page Kit shows still works. ---------- */
  /* home: "My interview is on" opens the plan already fitted to that date */
  var onf = $("[data-on]");
  if (onf) onf.addEventListener("submit", function (e) {
    e.preventDefault();
    var v = $("input", onf).value, to = $("a[href*='superday-prep']", onf.parentNode).getAttribute("href");
    if (v) location.href = to + "#on-" + v;
  });

  /* our own tagged links (?utm_source=instagram&utm_campaign=bio): remember the tag for this visit and send it with the sign-up */
  var tags = {};
  try {
    tags = JSON.parse(w.sessionStorage.getItem("ib-src") || "{}") || {};
    ["utm_source", "utm_campaign"].forEach(function (k) {
      var v = new URLSearchParams(location.search).get(k);
      if (v && /^[\w-]{1,40}$/.test(v)) tags[k] = v;
    });
    if (tags.utm_source) w.sessionStorage.setItem("ib-src", JSON.stringify(tags));
  } catch (e) { tags = {}; }

  /* ---------- counting (public site only; see functions/api/hit.js). Adds one to a daily total: no cookie, no ID, nothing about the person.
     The tab remembers where the visit started until it is closed. Asking not to be tracked (GPC or Do Not Track) switches it off. ---------- */
  var meter = $('meta[name="ib-count"]'), start = null;
  var off = !meter || navigator.globalPrivacyControl || navigator.doNotTrack === "1";
  function sess(k, v) { try { if (v !== undefined) w.sessionStorage.setItem(k, v); return w.sessionStorage.getItem(k); } catch (e) { return null; } }
  function came() {
    if (tags.utm_source) return tags.utm_source;
    var h = "";
    try { h = d.referrer ? new URL(d.referrer).hostname.replace(/^(www|l|m|lm)\./, "") : ""; } catch (e) { }
    if (!h || h === location.hostname) return "direct";
    return h.replace(/\.(com|org|net|co|io|it|co\.uk)$/, "").replace(/[^\w-]+/g, "-").slice(0, 40);
  }
  function count(e, item) {
    if (off) return;
    if (!start) {
      try { start = JSON.parse(sess("ib-start") || "null"); } catch (x) { start = null; }
      if (!start) { start = { s: came(), l: location.pathname }; sess("ib-start", JSON.stringify(start)); post("visit"); }
      if (tags.utm_source) start.s = tags.utm_source;
    }
    post(e, item);
  }
  function post(e, item) {
    var b = JSON.stringify({ e: e, p: location.pathname, s: start.s, c: tags.utm_campaign || "", l: start.l, i: item || "" }), to = meter.getAttribute("content");
    if (!(navigator.sendBeacon && navigator.sendBeacon(to, b)) && w.fetch) w.fetch(to, { method: "POST", body: b, keepalive: true })["catch"](function () { });
  }
  w.__count = count;
  count("view");
  if (/^\/thanks\/order\//.test(location.pathname) && !sess("ib-order")) { sess("ib-order", "1"); count("order"); }
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[data-reel], a[href*='payhip.com/b/']");
    if (!a) return;
    if (a.hasAttribute("data-reel")) { /* a Reel's row on the links page: from here on, this visit belongs to that Reel */
      tags.utm_source = tags.utm_source || "instagram"; tags.utm_campaign = "reel-" + a.getAttribute("data-reel");
      if (meter) sess("ib-src", JSON.stringify(tags));
      count("reel");
    } else count("buy", (/^\/products\/([\w-]+)/.exec(location.pathname) || [])[1] || (a.getAttribute("data-item") || ""));
  });
  $$("form.sub").forEach(function (f) {
    Object.keys(tags).forEach(function (k) {
      var i = d.createElement("input");
      i.type = "hidden"; i.name = "fields[" + k + "]"; i.value = tags[k];
      f.appendChild(i);
    });
    f.addEventListener("submit", function (e) {
      var b = $("button", f);
      if (b) { b.setAttribute("disabled", ""); b.textContent = "Sending\u2026"; }
      if (!w.fetch || !w.FormData || f.__native) return;
      e.preventDefault();
      var key = f.getAttribute("data-f") || "", done = false;
      var native = function () { if (done) return; done = true; f.__native = 1; HTMLFormElement.prototype.submit.call(f); };
      var t = w.setTimeout(native, 9000);
      w.fetch(f.action, { method: "POST", body: new FormData(f), headers: { Accept: "application/json" } })
        .then(function (r) { return r.ok ? r.json() : null; })
        .then(function (j) {
          w.clearTimeout(t);
          if (done) return;
          if (j && j.status === "success") { done = true; count("lead", key); w.location.href = "/thanks/" + (key ? key + "/" : ""); }
          else native();
        })["catch"](function () { w.clearTimeout(t); native(); });
    });
  });
  /* back/forward cache: re-enable a form left in its sending state */
  w.addEventListener("pageshow", function (e) {
    if (!e.persisted) return;
    $$("form.sub button[disabled]").forEach(function (b) { b.removeAttribute("disabled"); b.textContent = b.getAttribute("data-label") || "Send"; });
  });
})();
