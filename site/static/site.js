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
  var hdr = $(".hdr"), sticky = $(".sticky"), lastY = w.scrollY, menuOpen = false, blockers = 0, ticking = false;
  function onScroll() {
    ticking = false;
    var y = w.scrollY, dy = y - lastY;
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
    $$("form.sub, .cta-band, footer.ftr").forEach(function (el) { so.observe(el); });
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
        if (!e.isIntersecting) return;
        var el = e.target;
        el.classList.add("is-in");
        if (el.hasAttribute("data-count")) countUp(el);
        io.unobserve(el);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    targets.forEach(function (el) { io.observe(el); });
  }

  /* ---------- desktop only: magnetic buttons, cursor dot, parallax ---------- */
  if (FINE && !RM) {
    $$(".btn, [data-magnetic]").forEach(function (b) {
      if (b.closest("form.sub")) return; /* keep the submit button steady inside its pill */
      b.addEventListener("pointermove", function (e) {
        var r = b.getBoundingClientRect(), x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2;
        b.style.transform = "translate3d(" + (x * 0.18).toFixed(1) + "px," + (y * 0.28).toFixed(1) + "px,0)";
      });
      b.addEventListener("pointerleave", function () { b.style.transform = ""; });
    });

    var cur = d.createElement("div"), cx = -100, cy = -100, tx = -100, ty = -100, running = false;
    cur.className = "cursor"; cur.setAttribute("aria-hidden", "true"); d.body.appendChild(cur); html.classList.add("has-cursor");
    function loop() {
      cx += (tx - cx) * 0.2; cy += (ty - cy) * 0.2;
      cur.style.transform = "translate3d(" + cx.toFixed(1) + "px," + cy.toFixed(1) + "px,0)";
      if (Math.abs(tx - cx) > 0.1 || Math.abs(ty - cy) > 0.1) w.requestAnimationFrame(loop); else running = false;
    }
    d.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse") return;
      tx = e.clientX; ty = e.clientY;
      if (!cur.classList.contains("is-on")) { cx = tx; cy = ty; cur.classList.add("is-on"); }
      cur.classList.toggle("is-link", !!(e.target.closest && e.target.closest("a, button, summary, input, label")));
      if (!running) { running = true; w.requestAnimationFrame(loop); }
    }, { passive: true });
    d.addEventListener("pointerleave", function () { cur.classList.remove("is-on"); });

    var px = $$("[data-parallax]");
    if (px.length) {
      var pt = false;
      var para = function () {
        pt = false;
        var vh = w.innerHeight;
        px.forEach(function (el) {
          var r = el.getBoundingClientRect(), k = parseFloat(el.getAttribute("data-parallax")) || 0.1;
          if (r.bottom < -200 || r.top > vh + 200) return;
          el.style.transform = "translate3d(0," + ((r.top + r.height / 2 - vh / 2) * -k).toFixed(1) + "px,0)";
        });
      };
      w.addEventListener("scroll", function () { if (!pt) { pt = true; w.requestAnimationFrame(para); } }, { passive: true });
      para();
    }
  }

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

  /* ---------- home: the 30-day plan teaser (hover, focus or first tap previews a day) ---------- */
  var plan = $("[data-plan]"), pread = $(".pg__read");
  if (plan && pread) (function () {
    var tiles = $$(".pg__d", plan), cur = null, ptr = "mouse", tm;
    function show(t) {
      if (t === cur) return;
      if (cur) cur.classList.remove("is-on");
      cur = t; t.classList.add("is-on"); pread.classList.add("is-swap"); clearTimeout(tm);
      tm = setTimeout(function () {
        $('[data-pg="n"]', pread).textContent = "Day " + ("0" + t.getAttribute("data-day")).slice(-2);
        $('[data-pg="t"]', pread).textContent = t.getAttribute("data-t");
        $('[data-pg="l"]', pread).textContent = t.getAttribute("data-l");
        $('[data-pg="k"]', pread).textContent = t.getAttribute("data-k");
        pread.classList.remove("is-swap");
      }, RM ? 0 : 200);
    }
    tiles.forEach(function (t) {
      t.addEventListener("pointerdown", function (e) { ptr = e.pointerType; });
      t.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") show(t); });
      t.addEventListener("focus", function () { try { if (t.matches(":focus-visible")) show(t); } catch (x) { show(t); } });
      t.addEventListener("click", function (e) { if (ptr !== "mouse" && t !== cur) { e.preventDefault(); show(t); } ptr = "mouse"; });
    });
    if (tiles[0]) { tiles[0].classList.add("is-on"); cur = tiles[0]; }
  })();

  /* ---------- forms: a sending state, then the normal post to Kit ---------- */
  $$("form.sub").forEach(function (f) {
    f.addEventListener("submit", function () {
      var b = $("button", f);
      if (b) { b.setAttribute("disabled", ""); b.textContent = "Sending…"; }
    });
  });
  /* back/forward cache: re-enable a form left in its sending state */
  w.addEventListener("pageshow", function (e) {
    if (!e.persisted) return;
    $$("form.sub button[disabled]").forEach(function (b) { b.removeAttribute("disabled"); b.textContent = b.getAttribute("data-label") || "Send"; });
  });
})();
