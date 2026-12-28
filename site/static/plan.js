/* The 30-day Superday plan (W7, 14 Dec 2026). Loaded only on /superday-prep/, after site.js.
   Progress and the Superday date live in this browser (localStorage "ib-plan"). Without this file every day is open
   and the page reads top to bottom; print always shows every day. */
(function () {
  "use strict";
  var d = document, w = window, html = d.documentElement;
  var root = d.querySelector(".sp-plan");
  if (!root) return;
  var RM = w.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var KEY = "ib-plan", N = 30, SD = 29, DAY = 864e5;
  /* what to keep when time is short, most useful first; day 28 (light review) and day 27 (logistics) always sit at the end */
  var FIRST = [28, 2, 12, 4, 8, 3, 22, 27, 5, 16, 17, 9, 23, 24, 13, 10, 15, 18, 6, 11, 19, 1, 20, 25, 26, 14, 21, 7];
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var WD = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];

  var days = $$(".sp-day"), byN = {}, titles = {};
  days.forEach(function (el) { var n = +el.id.slice(4); el.setAttribute("data-day", n); byN[n] = el; titles[n] = $(".sp-day__t", el).textContent; });
  function pad(n) { return (n < 10 ? "0" : "") + n; }
  function mk(tag, cls, txt) { var e = d.createElement(tag); if (cls) e.className = cls; if (txt) e.textContent = txt; return e; }

  /* ---------- build what only works with this file: the controls on each day, the dial, the track ---------- */
  days.forEach(function (el) {
    var n = +el.getAttribute("data-day"), btn = $(".sp-day__btn", el);
    btn.setAttribute("data-open", "");
    var m = mk("span", "sp-day__m"), dt = mk("span", "sp-day__date"), s = mk("span", "sp-day__st");
    dt.setAttribute("data-date-of", n); s.setAttribute("data-st", "");
    m.appendChild(dt); m.appendChild(s);
    btn.insertBefore(m, $(".sp-day__ch", btn));
    var dn = mk("button", "sp-done");
    dn.type = "button"; dn.setAttribute("aria-pressed", "false"); dn.setAttribute("data-done", n);
    dn.appendChild(mk("span", "vh", "Day " + n + " done")); dn.appendChild(mk("i"));
    el.insertBefore(dn, $(".sp-day__b", el));
    var f = mk("div", "sp-day__f"), nb = mk("button", "btn btn--sm", n < N ? "Done, go to Day " + pad(n + 1) : "Done, plan complete");
    nb.type = "button"; nb.setAttribute("data-done-next", n);
    f.appendChild(nb); $(".sp-day__in", el).appendChild(f);
  });
  var SVG = "http://www.w3.org/2000/svg";
  function sv(tag, at) { var e = d.createElementNS(SVG, tag); for (var k in at) e.setAttribute(k, at[k]); return e; }
  $$("[data-dial]").forEach(function (dl) {
    var s = sv("svg", { viewBox: "0 0 240 240" });
    s.appendChild(sv("circle", { "class": "dl__ring", cx: 120, cy: 120, r: 112 }));
    s.appendChild(sv("circle", { "class": "dl__ring dl__ring--in", cx: 120, cy: 120, r: 94 }));
    s.appendChild(sv("circle", { "class": "dl__arc", cx: 120, cy: 120, r: 103, pathLength: 30, transform: "rotate(-90 120 120)" }));
    for (var i = 0; i < N; i++) {
      var big = i % 5 === 0;
      s.appendChild(sv("line", { "class": "dl__t" + (big ? " dl__t--5" : ""), "data-i": i + 1, x1: 120, y1: big ? 14 : 17, x2: 120, y2: 31, transform: "rotate(" + i * 12 + " 120 120)" }));
      if (big) {
        var a = i * 12 * Math.PI / 180, t = sv("text", { "class": "dl__n", x: (120 + 64 * Math.sin(a)).toFixed(1), y: (123.2 - 64 * Math.cos(a)).toFixed(1) });
        t.textContent = pad(i + 1); s.appendChild(t);
      }
    }
    var g = sv("g", { "class": "dl__hand" });
    g.appendChild(sv("line", { x1: 120, y1: 36, x2: 120, y2: 45 }));
    g.appendChild(sv("circle", { cx: 120, cy: 36, r: 2.6 }));
    s.appendChild(g);
    dl.insertBefore(s, dl.firstChild);
  });
  var tk = $("[data-track]");
  if (tk) days.forEach(function (el, i) {
    var n = +el.getAttribute("data-day"), a = mk("a", "tk__c" + (i && el.getAttribute("data-w") !== days[i - 1].getAttribute("data-w") ? " tk__c--s" : ""));
    a.href = "#day-" + n; a.setAttribute("data-cell", n); a.setAttribute("aria-label", "Day " + n + ", " + titles[n]);
    tk.appendChild(a);
  });

  /* ---------- state ---------- */
  var st = { done: [], date: "", set: "" };
  try {
    var raw = JSON.parse(w.localStorage.getItem(KEY) || "null");
    if (raw && Array.isArray(raw.done)) st.done = raw.done.filter(function (n) { return n >= 1 && n <= N; });
    if (raw && /^\d{4}-\d{2}-\d{2}$/.test(raw.date || "")) st.date = raw.date;
    if (raw && /^\d{4}-\d{2}-\d{2}$/.test(raw.set || "")) st.set = raw.set;
  } catch (e) { /* private mode or blocked storage: the plan still works for this visit */ }
  function save() { try { w.localStorage.setItem(KEY, JSON.stringify({ v: 1, done: st.done, date: st.date, set: st.set })); } catch (e) { } }
  function isDone(n) { return st.done.indexOf(n) > -1; }
  function setDone(n, on) {
    var i = st.done.indexOf(n);
    if (on && i < 0) st.done.push(n);
    if (!on && i > -1) st.done.splice(i, 1);
    st.done.sort(function (a, b) { return a - b; });
    save();
  }

  /* ---------- dates: day 29 is the Superday, so day n falls on Superday + (n - 29) ---------- */
  function parse(s) { var p = s.split("-"); return Date.UTC(+p[0], +p[1] - 1, +p[2]); }
  function todayUTC() { var t = new Date(); return Date.UTC(t.getFullYear(), t.getMonth(), t.getDate()); }
  function fmt(ms, wd) { var x = new Date(ms); return (wd ? WD[x.getUTCDay()] + " " : "") + x.getUTCDate() + " " + MON[x.getUTCMonth()]; }
  function iso(ms) { return new Date(ms).toISOString().slice(0, 10); }
  /* The plan for an interview on `sd`, made on `from`. 28 days or more: one lesson a day. Fewer: up to two a day (three in the
     last three days), the most useful first, still in teaching order. Returns the date of each lesson and what did not fit. */
  function schedule(from, sd) {
    var left = Math.round((sd - from) / DAY), at = {}, keep, i, n;
    at[SD] = sd; at[N] = sd + DAY;
    if (left >= SD - 1) { for (n = 1; n < SD; n++) at[n] = sd + (n - SD) * DAY; return { at: at, left: left, skip: [], per: 1 }; }
    left = Math.max(0, left);
    var room = left === 0 ? 1 : left * (left <= 3 ? 3 : 2);
    keep = FIRST.slice(0, room).sort(function (a, b) { return a - b; });
    for (i = 0; i < keep.length; i++) at[keep[i]] = from + Math.min(Math.floor(i * Math.max(1, left) / keep.length), Math.max(0, left - 1)) * DAY;
    return { at: at, left: left, skip: FIRST.filter(function (x) { return keep.indexOf(x) < 0; }).sort(function (a, b) { return a - b; }), per: Math.ceil(keep.length / Math.max(1, left)) };
  }
  var plan = null;
  function replan() {
    if (!st.date) { plan = null; return; }
    var sd = parse(st.date), from = st.set ? parse(st.set) : sd - (SD - 1) * DAY;
    plan = schedule(Math.min(from, sd), sd);
  }
  function dateOf(n) { return plan && plan.at[n] !== undefined ? plan.at[n] : null; }
  function daysLeft() { return st.date ? Math.round((parse(st.date) - todayUTC()) / DAY) : null; }
  /* lesson to do now: today's first open one, else the first open one before today, else null when the plan has not started or is over */
  function todayN() {
    if (!plan) return null;
    var t = todayUTC(), n, last = null;
    for (n = 1; n <= N; n++) if (dateOf(n) === t) { if (!isDone(n)) return n; last = n; }
    if (last) return last;
    if (plan.skip.length === 0 && plan.left >= SD - 1) return SD - daysLeft();
    for (n = 1; n <= N; n++) if (dateOf(n) !== null && dateOf(n) < t && !isDone(n)) return n;
    return daysLeft() < -1 ? N + 1 : null;
  }
  function nextN() { for (var n = 1; n <= N; n++) if (!isDone(n) && (!plan || dateOf(n) !== null)) return n; return null; }
  function current() {
    var t = todayN();
    if (t !== null && t >= 1 && t <= N) return t;
    return nextN() || N;
  }

  /* ---------- render ---------- */
  var resume = $("[data-resume]"), status = $("[data-status]"), dateIn = $("[data-date]"), dateClear = $("[data-date-clear]");
  var printDate = $("[data-print-date]");
  function render() {
    replan();
    var cur = current(), t = todayN(), nx = nextN(), done = st.done.length, short = plan && plan.left < SD - 1;
    days.forEach(function (el) {
      var n = +el.getAttribute("data-day"), dn = isDone(n);
      el.classList.toggle("is-done", dn);
      el.classList.toggle("is-cur", n === cur && !dn);
      var b = $("[data-done]", el);
      b.setAttribute("aria-pressed", dn ? "true" : "false");
      var s = $("[data-st]", el);
      s.textContent = dn ? "Done" : (plan && dateOf(n) === null ? "If you have time" : (dateOf(n) === todayUTC() ? "Today" : (n === cur ? "Next" : "")));
      el.classList.toggle("is-skip", !!plan && dateOf(n) === null);
      var dt = $("[data-date-of]", el), ms = dateOf(n);
      dt.textContent = ms === null ? "" : fmt(ms, true);
      $(".sp-day__m", el).hidden = !dt.textContent && !s.textContent;
    });
    $$("[data-done-n]").forEach(function (e) { e.textContent = e.closest(".dl") ? pad(done) : done; });
    $$("[data-dial]").forEach(function (dl) {
      $$(".dl__t", dl).forEach(function (tk) {
        var i = +tk.getAttribute("data-i");
        tk.classList.toggle("is-done", isDone(i));
        tk.classList.toggle("is-cur", i === cur && !isDone(i));
      });
      $(".dl__arc", dl).setAttribute("stroke-dasharray", done + " 30");
      dl.style.setProperty("--a", ((cur - 1) * 12) + "deg");
    });
    $$("[data-cell]").forEach(function (c) {
      var n = +c.getAttribute("data-cell");
      c.classList.toggle("is-done", isDone(n));
      c.classList.toggle("is-cur", n === cur && !isDone(n));
    });
    $$("[data-week]").forEach(function (wk) {
      var k = wk.getAttribute("data-week"), list = $$(".sp-day", wk), c = list.filter(function (e) { return e.classList.contains("is-done"); }).length;
      $$('[data-wk-n="' + k + '"]').forEach(function (e) { e.textContent = c; });
      var bar = $('[data-wk-bar="' + k + '"]');
      if (bar) bar.style.setProperty("--p", c / list.length);
    });
    var msg;
    if (done === N) msg = "<b>All thirty days done.</b> Good luck on the day.";
    else if (short && daysLeft() >= 0) msg = (daysLeft() === 0 ? "Your interview is <b>today</b>." : "<b>" + daysLeft() + (daysLeft() === 1 ? " day" : " days") + "</b> to go.") + (nx ? " Now: Day " + pad(cur) + ", " + esc(titles[cur]) + "." : "");
    else if (t !== null && t < 1) msg = "Day 01 is <b>" + fmt(dateOf(1), true) + "</b>, " + (1 - t) + (1 - t === 1 ? " day" : " days") + " from now.";
    else if (t !== null && t > N) msg = "Your interview has passed. <b>" + done + " of 30</b> days done.";
    else if (t !== null) msg = "Today is <b>Day " + pad(t) + "</b>, " + esc(titles[t]) + "." + (nx && nx < t ? " Behind? Start with Day " + pad(nx) + "." : "");
    else msg = nx ? (done ? "Next: <b>Day " + pad(nx) + "</b>, " + esc(titles[nx]) + "." : "Next: Day 01, " + esc(titles[1]) + ".") : "";
    if (status) status.innerHTML = msg;
    if (resume) {
      resume.setAttribute("href", "#day-" + cur);
      resume.textContent = done === N ? "Review the plan" : (done || t !== null ? "Go to Day " + pad(cur) : "Start with Day 01");
    }
    planner();
    if (dateIn && dateIn.value !== st.date) dateIn.value = st.date;
    if (dateClear) dateClear.hidden = !st.date;
    if (printDate) printDate.textContent = st.date ? "Interview: " + fmt(parse(st.date), true) + " " + st.date.slice(0, 4) + "." : "";
  }
  /* the plan by date: one row per day left, each lesson a link to its card */
  var pl = $("[data-planner]");
  function planner() {
    if (!pl) return;
    pl.hidden = !plan || daysLeft() < 0;
    if (pl.hidden) return;
    var by = {}, keys, t = todayUTC(), left = daysLeft(), ul = $("[data-pl-rows]", pl), n;
    for (n = 1; n <= N; n++) if (dateOf(n) !== null) (by[dateOf(n)] = by[dateOf(n)] || []).push(n);
    keys = Object.keys(by).map(Number).sort(function (a, b) { return a - b; });
    $("[data-pl-h]", pl).textContent = left === 0 ? "Your interview is today." : left + (left === 1 ? " day" : " days") + " to your interview.";
    $("[data-pl-p]", pl).textContent = left > SD - 1 ? "You have more than the plan needs. It starts on " + fmt(keys[0], true) + ", one lesson a day. Start earlier if you can."
      : left === 0 ? "Read this once, then stop. Good luck."
      : plan.left >= SD - 1 ? "One lesson a day."
      : plan.skip.length ? "There is no time for all of it, so these are the lessons that matter most, up to " + (plan.per === 1 ? "one" : plan.per === 2 ? "two" : "three") + " a day. The rest stay open below."
        : "Every lesson fits, two on some days.";
    ul.textContent = "";
    keys.forEach(function (k) {
      var li = mk("li", k === t ? "is-today" : (k < t ? "is-past" : "")), dd = mk("div", "pl__l");
      li.appendChild(mk("span", "pl__d", k === t ? "Today" : fmt(k, true)));
      by[k].forEach(function (n) { var a = mk("a", isDone(n) ? "is-done" : "", titles[n]); a.href = "#day-" + n; dd.appendChild(a); });
      li.appendChild(dd); ul.appendChild(li);
    });
    var more = $("[data-pl-more]", pl);
    var far = keys.length > 8;
    more.hidden = !far || pl.classList.contains("is-all");
    if (far && !pl.classList.contains("is-all")) {
      var from = 0; keys.forEach(function (k, i) { if (k < t) from = i; });
      Array.prototype.forEach.call(ul.children, function (li, i) { li.hidden = i < from || i > from + 6; });
      more.textContent = "Show all " + keys.length + " days";
    }
  }
  function esc(s) { var e = d.createElement("span"); e.textContent = s; return e.innerHTML; }

  /* ---------- open and close ---------- */
  function setOpen(el, open) {
    el.classList.toggle("is-open", open);
    $("[data-open]", el).setAttribute("aria-expanded", open ? "true" : "false");
  }
  function go(n, smooth) {
    var el = byN[n];
    if (!el) return;
    setOpen(el, true);
    var top = el.getBoundingClientRect().top + w.scrollY - (parseFloat(getComputedStyle(html).scrollPaddingTop) || 0) - 50;
    w.scrollTo({ top: Math.max(0, top), behavior: smooth && !RM ? "smooth" : "auto" });
  }
  days.forEach(function (el) {
    var n = +el.getAttribute("data-day");
    $("[data-open]", el).addEventListener("click", function () { setOpen(el, !el.classList.contains("is-open")); });
    var b = $("[data-done]", el);
    b.addEventListener("click", function () {
      var on = !isDone(n);
      setDone(n, on);
      b.classList.remove("is-pop"); void b.offsetWidth; if (on) b.classList.add("is-pop");
      render();
    });
    var nx = $("[data-done-next]", el);
    if (nx) nx.addEventListener("click", function () {
      setDone(n, true);
      render();
      setOpen(el, false);
      if (n < N) w.setTimeout(function () { go(n + 1, true); }, RM ? 0 : 380);
    });
  });

  /* links to #day-n anywhere (the hero button, the route, the track, the home page grid) open that day */
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#day-"]');
    if (!a) return;
    var n = +a.getAttribute("href").slice(5);
    if (!byN[n]) return;
    e.preventDefault();
    history.replaceState(null, "", "#day-" + n);
    go(n, true);
  });

  w.addEventListener("hashchange", function () {
    var m = /^#day-(\d+)$/.exec(location.hash);
    if (m && byN[+m[1]]) go(+m[1], false);
  });

  /* ---------- date ---------- */
  function setDate(v) {
    st.date = /^\d{4}-\d{2}-\d{2}$/.test(v) ? v : "";
    st.set = st.date ? iso(todayUTC()) : "";
    if (pl) pl.classList.remove("is-all");
    save(); render();
    if (st.date && w.__count) w.__count("plan");
    if (st.date) { days.forEach(function (el) { setOpen(el, false); }); setOpen(byN[current()], true); }
  }
  if (pl) $("[data-pl-more]", pl).addEventListener("click", function () { pl.classList.add("is-all"); planner(); });
  if (dateIn) dateIn.addEventListener("change", function () {
    setDate(dateIn.value);
  });
  if (dateClear) dateClear.addEventListener("click", function () { setDate(""); dateIn.focus(); });

  /* ---------- reset (asks twice, no dialog) ---------- */
  var rs = $("[data-reset]"), rt;
  if (rs) rs.addEventListener("click", function () {
    if (!rs.classList.contains("is-armed")) {
      rs.classList.add("is-armed"); rs.textContent = "Tap again to reset";
      rt = w.setTimeout(function () { rs.classList.remove("is-armed"); rs.textContent = "Reset progress"; }, 3500);
      return;
    }
    w.clearTimeout(rt); rs.classList.remove("is-armed"); rs.textContent = "Reset progress";
    st.done = []; save(); render();
  });

  /* ---------- print: every day open, then back as it was ---------- */
  var was = null;
  w.addEventListener("beforeprint", function () { was = days.map(function (e) { return e.classList.contains("is-open"); }); days.forEach(function (e) { setOpen(e, true); }); });
  w.addEventListener("afterprint", function () { if (was) days.forEach(function (e, i) { setOpen(e, was[i]); }); was = null; });
  $$("[data-print]").forEach(function (b) { b.addEventListener("click", function () { w.print(); }); });

  /* ---------- the day in view drives the track and the side panel ---------- */
  var views = $$("[data-view]"), cells = $$(".tk [data-cell]"), wlinks = $$("[data-wk-link]");
  function setView(n) {
    views.forEach(function (v) { v.textContent = "Day " + pad(n); });
    cells.forEach(function (c) { c.classList.toggle("is-view", +c.getAttribute("data-cell") === n); });
    var wk = byN[n] && byN[n].getAttribute("data-w");
    wlinks.forEach(function (a) { a.classList.toggle("is-on", a.getAttribute("data-wk-link") === wk); });
  }
  if ("IntersectionObserver" in w) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) setView(+e.target.getAttribute("data-day")); });
    }, { rootMargin: "-40% 0px -55% 0px" });
    days.forEach(function (el) { io.observe(el); });
  }

  /* ---------- start: everything closed except the day to do now (or the one in the address) ---------- */
  html.classList.add("sp-ready");
  days.forEach(function (el) { setOpen(el, false); });
  /* from the home page: /superday-prep/#on-2027-03-05 */
  var on = /^#on-(\d{4}-\d{2}-\d{2})$/.exec(location.hash);
  if (on) { setDate(on[1]); try { history.replaceState(null, "", location.pathname); } catch (e) { } }
  render();
  if (on && pl && !pl.hidden) w.setTimeout(function () { pl.scrollIntoView({ block: "start" }); }, 60);
  var h = /^#day-(\d+)$/.exec(location.hash), first = h && byN[+h[1]] ? +h[1] : current();
  setOpen(byN[first], true);
  setView(first);
  if (h && byN[+h[1]]) w.setTimeout(function () { go(+h[1], false); }, 60);
  w.__plan = { state: function () { return JSON.parse(JSON.stringify(st)); }, current: current, todayN: todayN, schedule: schedule, dateOf: dateOf, render: render };
})();
