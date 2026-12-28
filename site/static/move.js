/* Calm motion. Everything is finished in the page before this runs, so nothing depends on it: it only replays what is already there.
   With reduced motion switched on, nothing plays by itself. The steps still work, one tap at a time. */
(function (w, d) {
  "use strict";
  var RM = w.matchMedia("(prefers-reduced-motion: reduce)").matches, IO = "IntersectionObserver" in w;
  function all(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }
  function seen(el, part, fn) {
    var io = new IntersectionObserver(function (e) { if (e[e.length - 1].isIntersecting) { io.disconnect(); fn(); } }, { threshold: part, rootMargin: "0px 0px -8% 0px" });
    io.observe(el);
  }

  function again(box, name, fn) {
    var b = d.createElement("button"); b.type = "button"; b.className = "mv-again"; b.title = "Play again"; b.setAttribute("aria-label", "Play again: " + name);
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5v5h5M4.6 10A8 8 0 1 1 4 13"/></svg>'; b.addEventListener("click", fn); box.appendChild(b);
  }

  /* ---------- drawings: the rows arrive one after the other, then the note ---------- */
  function play(f, items, gap) {
    f.classList.add("mv", "mv--set"); items.forEach(function (x) { x.classList.remove("is-on"); });
    void f.offsetWidth; f.classList.remove("mv--set");
    clearTimeout(f._t);
    var i = 0;
    (function next() { if (i < items.length) { items[i++].classList.add("is-on"); f._t = setTimeout(next, gap); } else f._t = setTimeout(function () { f.classList.add("is-done"); }, 900); })();
  }
  if (!RM && IO) all(".fg").filter(function (f) { return f.tagName === "FIGURE"; }).forEach(function (f) {
    var items = all(".fg-bars>li,.fg-split>li,.fg-flow>li,.fg-range>li,.fg-two li,.fg-curve,.fg-tab,.fg-n", f);
    if (!items.length) return;
    var gap = Math.max(170, Math.min(520, 3200 / items.length));
    all(".fg-bars>li", f).forEach(function (li) { if (/^\s*[\u2212-]/.test((li.querySelector(":scope>b") || li).textContent)) li.classList.add("is-neg"); });
    again(f, f.querySelector("figcaption").textContent, function () { play(f, items, gap); }); f.classList.add("mv");
    seen(f, .3, function () { play(f, items, gap); });
  });

  /* ---------- the opening of the home page: each card tells its own story when it is on screen ---------- */
  all("[data-seq]").forEach(function (box) {
    if (RM || !IO) return;
    var items = all("[data-s]", box);
    function run() {
      box.classList.add("sq", "sq--set"); items.forEach(function (x) { x.classList.remove("is-on"); }); void box.offsetWidth; box.classList.remove("sq--set");
      (box._t || []).forEach(clearTimeout);
      box._t = items.map(function (x) { return setTimeout(function () { x.classList.add("is-on"); }, +x.getAttribute("data-s")); });
    }
    box.classList.add("sq");
    seen(box, .25, run);
    again(box, box.getAttribute("data-seq"), run);
  });

  /* ---------- step by step: one number moves at a time ---------- */
  all("[data-walk]").forEach(function (box) {
    var caps = all(".wk__c>li", box), rows = all("[data-at]", box), panel = box.querySelector(".wk__p"), N = caps.length, at = N, t = 0, on = false, tapped = false;
    var bar = box.querySelector(".wk__do"), pb = bar.querySelector("[data-play]"), back = bar.querySelector("[data-back]"), next = bar.querySelector("[data-next]"), num = bar.querySelector("[data-n]"), said = d.createElement("p");
    said.className = "wk__sr"; said.setAttribute("aria-live", "polite"); box.appendChild(said);
    function row(i) { return box.querySelector('[data-i="' + i + '"]'); }
    function show(k, move) {
      at = k;
      var from = k ? caps[k - 1].getAttribute("data-from") : "";
      caps.forEach(function (c, i) { c.classList.toggle("is-on", i === Math.max(k, 1) - 1); c.setAttribute("aria-hidden", String(i !== Math.max(k, 1) - 1)); });
      rows.forEach(function (r) { var a = +r.getAttribute("data-at"); r.classList.toggle("is-in", a <= k); r.classList.toggle("is-now", a === k); r.classList.toggle("is-land", !!(a === k && move && from && !RM)); r.classList.toggle("is-from", r.getAttribute("data-i") === from); });
      num.textContent = k + " of " + N; if (tapped) said.textContent = caps[k - 1].textContent; tapped = false; back.disabled = k <= 1; next.disabled = k >= N;
      pb.textContent = on ? "Pause" : k >= N ? "Play again" : "Play";
      if (move && from && !RM && panel.animate) fly(row(from), rows.filter(function (r) { return +r.getAttribute("data-at") === k; })[0]);
    }
    /* the number leaves the line it comes from and lands on the new one */
    function fly(a, b) {
      a = a.querySelector("b"); b = b.querySelector("b");
      var p = panel.getBoundingClientRect(), r = a.getBoundingClientRect(), s = b.getBoundingClientRect(), g = d.createElement("i");
      g.className = "wk__f"; g.textContent = a.textContent; g.setAttribute("aria-hidden", "true");
      g.style.left = r.right - p.left + "px"; g.style.top = r.top - p.top + "px"; panel.appendChild(g);
      var x = s.right - r.right, y = s.top - r.top, m = "translateX(-100%) ";
      g.animate([{ transform: m, opacity: 0 }, { opacity: 1, offset: .15 }, { transform: m + "translate(" + x / 2 + "px," + (y / 2 - 14) + "px)", opacity: 1, offset: .5 }, { transform: m + "translate(" + x + "px," + y + "px)", opacity: 0 }], { duration: 800, easing: "cubic-bezier(.45,0,.2,1)" }).onfinish = function () { g.remove(); };
    }
    function wait() { return Math.min(5200, 1100 + caps[at - 1].textContent.length * 38); }
    function stop() { on = false; clearTimeout(t); }
    function tick() { t = setTimeout(function () { if (at >= N) { stop(); show(at); return; } if (at + 1 >= N) on = false; show(at + 1, true); if (on) tick(); }, wait()); }
    function start() { on = true; show(at >= N ? 1 : at || 1, true); tick(); }
    pb.addEventListener("click", function () { if (on) { stop(); show(at); } else start(); });
    back.addEventListener("click", function () { stop(); tapped = true; show(Math.max(1, at - 1)); });
    next.addEventListener("click", function () { stop(); tapped = true; show(Math.min(N, at + 1), true); });
    d.addEventListener("visibilitychange", function () { if (d.hidden && on) { stop(); show(at); } });
    box.classList.add("is-live");
    if (RM || !IO) { show(N); return; }
    show(1); seen(box, .35, function () { if (at === 1 && !on) start(); });
    box._walk = { show: show, stop: stop, n: N };
  });
})(window, document);
