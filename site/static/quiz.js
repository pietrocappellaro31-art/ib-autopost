/* Readiness quiz: one question at a time, the reason after each, then the result. Nothing is stored or sent. */
(function () {
  "use strict";
  var box = document.querySelector("[data-quiz]");
  if (!box) return;
  var $ = function (s, r) { return (r || box).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || box).querySelectorAll(s)); };
  var qs = $$(".qz__q"), nav = $(".qz__nav"), next = $("[data-next]"), res = $(".qz__res"), bar = $(".qz__bar"), top = $(".qz__top"), priv = $(".qz__priv");
  var guideOf = {}, order = [];
  box.getAttribute("data-topics").split(" ").forEach(function (p) { p = p.split(":"); guideOf[p[0]] = p[1]; order.push(p[0]); });
  var at = 0, ans = [], pre = null;
  var m = /^#a([0-3])$/.exec(location.hash);
  if (m) pre = +m[1];

  function top0() {
    var y = box.getBoundingClientRect().top + window.scrollY - 60;
    if (window.scrollY > y) window.scrollTo(0, Math.max(0, y));
  }
  function show(i, focus) {
    at = i;
    qs.forEach(function (q, k) { q.classList.toggle("is-on", k === i); });
    nav.hidden = true;
    $("i", bar).style.width = (i / qs.length * 100) + "%";
    $(".qz__n").textContent = "Question " + (i + 1) + " of " + qs.length;
    box.classList.toggle("is-run", i > 0);
    if (focus) { var h = $("h2", qs[i]); h.tabIndex = -1; h.focus({ preventScroll: true }); top0(); }
  }
  function pick(q, b) {
    var bs = $$(".qz__o button", q), v = b.getAttribute("data-v"), right = q.getAttribute("data-right");
    if (q.classList.contains("is-done")) return;
    q.classList.add("is-done"); ans[qs.indexOf(q)] = v; b.classList.add("is-me");
    if (right === null) { step(); return; }
    bs.forEach(function (x) { x.disabled = true; if (x.getAttribute("data-v") === right) x.classList.add("is-right"); });
    if (v !== right) b.classList.add("is-wrong");
    var say = $(".qz__v", q); say.hidden = false;
    say.textContent = v === right ? "Right. Here is why." : "Not quite. Here is why.";
    nav.hidden = false;
    $(".qz__why", q).focus({ preventScroll: true });
    var r = next.getBoundingClientRect();
    if (r.bottom > window.innerHeight - 12) window.scrollBy({ top: r.bottom - window.innerHeight + 28, behavior: "smooth" });
  }
  function step() { if (at + 1 < qs.length) show(at + 1, true); else finish(); }

  function finish() {
    var by = {}, good = 0, total = 0, said = {};
    order.forEach(function (t) { by[t] = { n: 0, ok: 0, miss: [] }; });
    qs.forEach(function (q, i) {
      var t = q.getAttribute("data-topic");
      if (!t) { said[q.getAttribute("data-ask")] = ans[i]; return; }
      by[t].n++; total++;
      if (ans[i] === q.getAttribute("data-right")) { by[t].ok++; good++; }
      else by[t].miss.push(q);
    });
    /* weakest first; on a tie the earlier topic, because the later ones build on it */
    var weak = order.filter(function (t) { return by[t].ok < by[t].n; })
      .sort(function (a, b) { return by[a].ok / by[a].n - by[b].ok / by[b].n || order.indexOf(a) - order.indexOf(b); });
    var name = function (t) { return $('[data-row="' + t + '"] b').textContent; };
    var mid = function (t) { var s = name(t); return /^(DCF|LBO)$/.test(s) ? "the " + s : s.toLowerCase(); };
    (window.__tick || function (e, k, s) { e.textContent = k + s; })($(".qz__h"), good, " of " + total + ".");
    $(".qz__line").textContent = !weak.length ? "Every answer right. Now practice saying them out loud, with the reasons."
      : weak.length === 1 ? "One topic to work on: " + mid(weak[0]) + "."
        : "Start with " + mid(weak[0]) + ", then " + mid(weak[1]) + ".";
    order.forEach(function (t) {
      var li = $('[data-row="' + t + '"]'), r = by[t], l = $(".qz__l", li);
      li.className = r.ok === r.n ? "is-ok" : "is-weak";
      li.style.setProperty("--p", r.ok / r.n * 100 + "%"); li.style.setProperty("--d", order.indexOf(t) * 110 + 250 + "ms");
      $(".qz__s", li).textContent = r.ok + " of " + r.n;
      l.textContent = "";
      if (!r.miss.length) { l.textContent = "Solid on these."; return; }
      r.miss.forEach(function (q) {
        var a = document.createElement("a"); a.href = q.getAttribute("data-href");
        a.textContent = q.getAttribute("data-short"); l.appendChild(a);
      });
    });
    var guide = weak.length ? guideOf[weak[0]] : said.story !== "yes" ? "why" : "dcf";
    var offer = said.stage === "model" ? "model" : said.stage === "apply" && !weak.length ? "resume" : weak.length ? weak[0] : said.story !== "yes" ? "behavioral" : "dcf";
    $$("[data-guide]").forEach(function (x) { x.hidden = x.getAttribute("data-guide") !== guide; });
    $$("[data-offer]").forEach(function (x) { x.hidden = x.getAttribute("data-offer") !== offer; });
    qs.forEach(function (q) { q.classList.remove("is-on"); });
    nav.hidden = true; bar.hidden = true; top.hidden = true; priv.hidden = true; res.hidden = false;
    last = { good: good, total: total }; $(".qz__card").hidden = true; $("[data-share]").hidden = false;
    if (window.__count) window.__count("quiz", String(good));
    res.focus({ preventScroll: true }); window.scrollTo(0, 0);
  }
  /* ---------- the score card: a 1080 x 1920 picture for Stories, drawn here in the browser and sent nowhere ---------- */
  var last = null, SITE = $(".qz__sh").getAttribute("data-site"), HOST = SITE.replace(/^https?:\/\//, "");
  function card() {
    var c = document.createElement("canvas"), x = c.getContext("2d"), F = getComputedStyle(document.body).fontFamily, i;
    c.width = 1080; c.height = 1920;
    function t(s, px, y, w, col) { x.font = w + " " + px + "px " + F; x.fillStyle = col; x.fillText(s, 96, y); return x.measureText(s).width; }
    x.fillStyle = "#000"; x.fillRect(0, 0, 1080, 1920);
    x.fillStyle = "#1C1C1E"; round(72, 640, 936, 640, 48);
    /* Instagram covers about 250 px at the top and the bottom, so everything sits between 300 and 1600 */
    t("Investment Banking Interviews", 44, 350, 600, "#F5F5F7");
    t("I took the two-minute", 84, 480, 600, "#F5F5F7"); t("interview quiz.", 84, 576, 600, "#F5F5F7");
    x.save(); x.translate(48, 0);
    var w = t(String(last.good), 340, 980, 700, "#FF5A33");
    x.font = "600 120px " + F; x.fillStyle = "#F5F5F7"; x.fillText("of " + last.total, 96 + w + 36, 980);
    x.restore();
    for (i = 0; i < last.total; i++) { x.fillStyle = i < last.good ? "#FF5A33" : "#3A3A3C"; round(144 + i * (792 / last.total), 1070, 792 / last.total - 14, 26, 13); }
    x.save(); x.translate(48, 0); t("Accounting, valuation, DCF, M&A, LBO", 42, 1190, 400, "#A1A1A6"); x.restore();
    t("Can you beat it?", 92, 1420, 700, "#F5F5F7");
    t(HOST + "/quiz", 46, 1500, 500, "#A1A1A6");
    t("Don't just memorize. Understand.", 40, 1580, 400, "#A1A1A6");
    function round(l, top, wd, h, r) { x.beginPath(); x.moveTo(l + r, top); x.arcTo(l + wd, top, l + wd, top + h, r); x.arcTo(l + wd, top + h, l, top + h, r); x.arcTo(l, top + h, l, top, r); x.arcTo(l, top, l + wd, top, r); x.fill(); }
    return c;
  }
  $("[data-share]").addEventListener("click", function () {
    if (!last) return;
    var url = card().toDataURL("image/png"), box2 = $(".qz__card"), img = $("img", box2), send = $("[data-send]"), file = null;
    img.src = url; img.alt = "Your score card: " + last.good + " of " + last.total;
    $("[data-save]").href = url;
    box2.hidden = false; this.hidden = true;
    if (window.__count) window.__count("share");
    try {
      var bin = atob(url.split(",")[1]), a = new Uint8Array(bin.length), i;
      for (i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i);
      file = new File([a], "my-interview-score.png", { type: "image/png" });
      send.hidden = !(navigator.canShare && navigator.canShare({ files: [file] }));
    } catch (e) { send.hidden = true; }
    send.onclick = function () {
      navigator.share({ files: [file], text: "I got " + last.good + " of " + last.total + ". Can you beat it? " + SITE + "/quiz/?utm_source=share&utm_campaign=quiz-score" })["catch"](function () { });
    };
  });

  function start() {
    ans = []; res.hidden = true; bar.hidden = false; top.hidden = false; priv.hidden = false;
    qs.forEach(function (q) {
      q.classList.remove("is-done", "is-on");
      $$("button", q).forEach(function (b) { b.disabled = false; b.className = ""; });
      var v = $(".qz__v", q); if (v) v.hidden = true;
    });
  }
  qs.forEach(function (q) { $$(".qz__o button", q).forEach(function (b) { b.addEventListener("click", function () { pick(q, b); }); }); });
  next.addEventListener("click", step);
  $("[data-again]").addEventListener("click", function () { start(); show(0, true); });
  box.classList.add("is-js"); start(); show(0);
  /* arriving from the home page with the first question already answered: that one comes first, where they are now comes next */
  if (pre !== null) {
    var list = $(".qz__list"); list.insertBefore(qs[1], qs[0]); qs = $$(".qz__q"); show(0);
    pick(qs[0], $('[data-v="' + pre + '"]', qs[0]));
    try { history.replaceState(null, "", location.pathname + location.search); } catch (e) { /* not allowed in some viewers */ }
  }
})();
