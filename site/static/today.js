/* Question of the day: which question it is depends on the visitor's own date. The run of days stays in this browser. */
(function () {
  "use strict";
  var box = document.querySelector("[data-today]");
  if (!box) return;
  var $ = function (s) { return box.querySelector(s); }, $$ = function (s) { return Array.prototype.slice.call(box.querySelectorAll(s)); };
  var N = +box.getAttribute("data-n"), PER = +box.getAttribute("data-per"), SITE = box.getAttribute("data-site"), HOST = SITE.replace(/^https?:\/\//, "");
  var src = $("[data-src]").getAttribute("href"), tail = src.charAt(0) === "/" ? "" : "index.html"; /* the private preview is not served from a root */
  var DAYS = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday".split(" "), MON = "January February March April May June July August September October November December".split(" ");
  var now = new Date(), day = Math.floor(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 864e5), cur = null, files = {};
  var det = $("[data-open]"), btn = $("summary .btn"), share = $(".td__sh"), pic = $("[data-box]"), keep = $("[data-keep]");

  function at(d) { return ((d % N) + N) % N; }
  function load(d) {
    var i = at(d), f = Math.floor(i / PER) + 1;
    files[f] = files[f] || fetch(src.replace("1.json", f + ".json")).then(function (r) { if (!r.ok) throw 0; return r.json(); });
    return files[f].then(function (l) { return l[i % PER]; });
  }
  function link(s) { return src.replace("today/1.json", "questions/" + s + "/") + tail; }
  function read(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function write(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* private mode: the card still works */ } }

  function run() {
    var r = read("ibi-today"), n = r && r.length === 2 && r[1] >= day - 1 ? r[0] : 0;
    $("[data-run]").textContent = n > 1 ? n + " days in a row." : n === 1 && r[1] === day ? "Day one. Come back tomorrow for the next." : "";
  }
  function paint(x) {
    cur = x;
    $("[data-date]").textContent = DAYS[now.getDay()] + ", " + MON[now.getMonth()] + " " + now.getDate();
    $("[data-t]").textContent = x.t; $("[data-q]").textContent = x.q; $("[data-a]").textContent = x.a;
    $("[data-e]").textContent = x.e; $("[data-ebox]").hidden = !x.e; $("[data-full]").setAttribute("href", link(x.s));
    share.hidden = false; keep.hidden = false; run();
  }
  det.addEventListener("toggle", function () {
    btn.textContent = det.open ? "Hide the answer" : "Show the answer";
    if (!det.open || !cur) return;
    var r = read("ibi-today");
    if (!r || r.length !== 2) r = [0, 0];
    if (r[1] !== day) write("ibi-today", [r[1] === day - 1 ? r[0] + 1 : 1, day]);
    run();
  });
  /* the flashcards on /practice/ read the same marks: 0 means missed, so the card comes up first there */
  keep.addEventListener("click", function () {
    var m = read("ibi-practice"); if (!m || typeof m !== "object" || Array.isArray(m)) m = {};
    m[cur.s] = [0, day]; write("ibi-practice", m);
    this.textContent = "Added. It comes first in practice mode."; this.disabled = true;
  });

  /* ---------- the picture: 1080 x 1920, drawn here and sent nowhere. Instagram covers about 250 px at the top and the bottom ---------- */
  function draw(kind) {
    var c = document.createElement("canvas"), x = c.getContext("2d"), F = getComputedStyle(document.body).fontFamily, L = 96, W = 888, ans = kind === "a", s, l, y, k;
    c.width = 1080; c.height = 1920;
    function font(px, w) { x.font = w + " " + px + "px " + F; }
    function lines(t, wd) { var o = [], b = "", i, a = t.split(" "), n; for (i = 0; i < a.length; i++) { n = b ? b + " " + a[i] : a[i]; if (x.measureText(n).width > wd && b) { o.push(b); b = a[i]; } else b = n; } o.push(b); return o; }
    function fit(t, sizes, w, wd, room, lead) { for (var i = 0; i < sizes.length; i++) { font(sizes[i], w); var o = lines(t, wd); if (o.length * sizes[i] * lead <= room || i === sizes.length - 1) return { l: o, px: sizes[i] }; } }
    function round(l, t, wd, h, r) { x.beginPath(); x.moveTo(l + r, t); x.arcTo(l + wd, t, l + wd, t + h, r); x.arcTo(l + wd, t + h, l, t + h, r); x.arcTo(l, t + h, l, t, r); x.arcTo(l, t, l + wd, t, r); x.fill(); }
    x.fillStyle = "#000"; x.fillRect(0, 0, 1080, 1920);
    font(40, 600); x.fillStyle = "#F5F5F7"; x.fillText("Investment Banking Interviews", L, 330);
    x.fillStyle = "#FF5A33"; font(44, 600); x.fillText(ans ? "The answer" : "Question of the day", L, 430);
    x.fillStyle = "#A1A1A6"; font(38, 400); x.fillText(cur.t, L, 486);
    if (!ans) {
      s = fit(cur.q, [116, 104, 94, 84, 74, 64], 700, W, 760, 1.12); y = 640; x.fillStyle = "#F5F5F7"; font(s.px, 700);
      for (k = 0; k < s.l.length; k++) { x.fillText(s.l[k], L, y + k * s.px * 1.12); }
      x.fillStyle = "#1C1C1E"; round(72, 1420, 936, 170, 40);
      x.fillStyle = "#F5F5F7"; font(46, 600); x.fillText("Say it out loud first.", 124, 1494);
      x.fillStyle = "#A1A1A6"; font(38, 400); x.fillText("Answer at " + HOST + "/today", 124, 1550);
    } else {
      l = fit(cur.q, [56, 50, 44], 700, W, 200, 1.18); y = 590; x.fillStyle = "#F5F5F7"; font(l.px, 700);
      for (k = 0; k < l.l.length; k++) x.fillText(l.l[k], L, y + k * l.px * 1.18);
      y += l.l.length * l.px * 1.18 + 10;
      s = fit(cur.a, [50, 46, 42, 38, 35, 32], 400, W - 56, 1500 - y - 80, 1.42);
      x.fillStyle = "#1C1C1E"; round(72, y, 936, s.l.length * s.px * 1.42 + 84, 40);
      x.fillStyle = "#F5F5F7"; font(s.px, 400);
      for (k = 0; k < s.l.length; k++) x.fillText(s.l[k], 124, y + 48 + s.px + k * s.px * 1.42);
      x.fillStyle = "#A1A1A6"; font(38, 400); x.fillText("The drawing: " + HOST + "/today", L, 1596);
    }
    return c;
  }
  function show(kind) {
    var url = draw(kind).toDataURL("image/png"), img = $("img"), send = $("[data-send]"), save = $("[data-save]"), file = null, name = kind === "a" ? "answer-of-the-day.png" : "question-of-the-day.png";
    img.src = url; img.alt = (kind === "a" ? "The answer: " + cur.a : "Question of the day: " + cur.q); save.href = url; save.setAttribute("download", name);
    $$(".td__two button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-pic") === kind)); });
    pic.hidden = false;
    try {
      var bin = atob(url.split(",")[1]), a = new Uint8Array(bin.length), i;
      for (i = 0; i < bin.length; i++) a[i] = bin.charCodeAt(i);
      file = new File([a], name, { type: "image/png" });
      send.hidden = !(navigator.canShare && navigator.canShare({ files: [file] }));
    } catch (e) { send.hidden = true; }
    send.onclick = function () { navigator.share({ files: [file] })["catch"](function () { }); };
  }
  $$("[data-pic]").forEach(function (b) { b.addEventListener("click", function () { if (cur) show(b.getAttribute("data-pic")); }); });

  /* the last six days, on /today/ only */
  var past = document.querySelector("[data-past]");
  function history() {
    if (!past) return;
    var ds = [1, 2, 3, 4, 5, 6];
    Promise.all(ds.map(function (k) { return load(day - k); })).then(function (l) {
      Array.prototype.forEach.call(past.querySelectorAll("a"), function (a, i) {
        var d = new Date(now.getFullYear(), now.getMonth(), now.getDate() - ds[i]);
        a.setAttribute("href", link(l[i].s)); a.querySelector(".idx").textContent = MON[d.getMonth()].slice(0, 3) + " " + d.getDate();
        a.querySelector(".t").textContent = l[i].q; a.querySelector(".m span").textContent = l[i].t;
      });
    })["catch"](function () { });
  }
  function go() { load(day).then(paint).then(history)["catch"](function () { /* offline: the question printed in the page stays */ }); }
  if (window.IntersectionObserver) {
    var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); go(); } }, { rootMargin: "900px" });
    io.observe(box);
  } else go();
  window.__today = { at: at, load: load, draw: function (k) { return draw(k); }, day: day };
})();
