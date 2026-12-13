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
