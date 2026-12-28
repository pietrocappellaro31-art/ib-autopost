/* Practice mode: rounds of ten flashcards. Marks live in this browser only, as {slug: [times known in a row, day it is due]}. */
(function () {
  "use strict";
  var box = document.querySelector("[data-practice]");
  if (!box) return;
  var $ = function (s) { return box.querySelector(s); };
  var KEY = "ibi-practice", ROUND = +box.getAttribute("data-round"), GAPS = box.getAttribute("data-gaps").split(" ").map(Number);
  var cards = [], by = {}, marks = {}, round = [], at = 0, missed = [], known = 0, topic = "all", names = {};
  var tail = $("[data-cards]").getAttribute("href").charAt(0) === "/" ? "" : "index.html"; /* the private preview is not served from a root */
  var start = $(".pr__start"), run = $(".pr__run"), end = $(".pr__end"), clear = document.querySelector("[data-clear]");
  Array.prototype.forEach.call(box.querySelectorAll(".pr__chip"), function (l) { names[l.querySelector("input").value] = l.querySelector("b").textContent; });

  /* days are counted in the visitor's own time zone, so "tomorrow" starts at their midnight */
  function today() { var d = new Date(); return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); }
  function load() {
    try { var m = JSON.parse(localStorage.getItem(KEY) || "{}"); if (m && typeof m === "object" && !Array.isArray(m)) return m; } catch (e) { /* private mode or broken data: start clean */ }
    return {};
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(marks)); } catch (e) { /* the round still works, it is just not kept */ } }
  function mark(s) { var m = marks[s]; return Array.isArray(m) && m.length === 2 ? m : null; }
  function pool(t) { return cards.filter(function (c) { return t === "all" || c.c === t; }); }
  function isMissed(c) { var m = mark(c.s); return !!m && m[0] === 0; }
  function isDue(c) { var m = mark(c.s); return !!m && m[0] > 0 && m[1] <= today(); }
  function isNew(c) { return !mark(c.s); }
  function n(k, one, many) { return k + " " + (k === 1 ? one : many); }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; } return a; }

  /* missed cards first, then the ones that are due, then new ones. "All topics" mixes the new ones; one topic keeps the learning order */
  function deal(t, only) {
    var p = pool(t), miss = shuffle(p.filter(isMissed));
    if (only) return miss.slice(0, ROUND);
    var fresh = p.filter(isNew), out = miss.concat(shuffle(p.filter(isDue)), t === "all" ? shuffle(fresh) : fresh);
    if (!out.length) out = p.slice().sort(function (a, b) { return mark(a.s)[1] - mark(b.s)[1]; });
    return out.slice(0, ROUND);
  }

  function home(focus) {
    run.hidden = true; end.hidden = true; start.hidden = false;
    var p = pool(topic), seen = p.filter(function (c) { return !isNew(c); }).length, miss = p.filter(isMissed).length, due = p.filter(isDue).length, any = Object.keys(marks).length > 0;
    Object.keys(names).forEach(function (t) {
      var q = pool(t), k = q.filter(function (c) { var m = mark(c.s); return m && m[0] > 0; }).length, el = $('[data-of="' + t + '"]');
      el.textContent = any ? k + " of " + q.length + " known" : n(q.length, "card", "cards");
      el.style.setProperty("--p", (k / q.length * 100) + "%");
    });
    $("[data-stat]").textContent = !any ? "Pick a topic, or mix them all."
      : !seen ? "You haven't started this topic yet."
        : miss || due ? "Waiting for you: " + [miss ? n(miss, "card", "cards") + " you missed" : "", due ? n(due, "card", "cards") + " to repeat" : ""].filter(Boolean).join(" and ") + "."
          : seen === p.length ? "You know all of these for now. They come back when it is time." : "Nothing to repeat today. " + n(p.length - seen, "new card", "new cards") + " left.";
    var go = $("[data-go]"), ms = $("[data-missed]"), size = deal(topic).length;
    go.disabled = false; go.textContent = "Start " + (size === 10 ? "ten" : size) + " " + (size === 1 ? "card" : "cards");
    ms.hidden = !miss; ms.textContent = "Only the " + (miss === 1 ? "one" : miss) + " I missed";
    clear.hidden = !any;
    if (focus) { go.focus({ preventScroll: true }); top0(); }
  }
  function top0() { var y = box.getBoundingClientRect().top + window.scrollY - 72; if (window.scrollY > y || y - window.scrollY > 200) window.scrollTo(0, Math.max(0, y)); }

  function begin(list) {
    if (!list.length) return;
    round = list; at = 0; missed = []; known = 0;
    start.hidden = true; end.hidden = true; run.hidden = false; card(); top0();
  }
  function card() {
    var c = round[at];
    $(".pr__n").textContent = "Card " + (at + 1) + " of " + round.length;
    $(".pr__bar i").style.width = (at / round.length * 100) + "%";
    $("[data-topic]").textContent = names[c.c]; $("[data-q]").textContent = c.q; $("[data-say]").textContent = c.a;
    $("[data-ex]").textContent = c.e; $("[data-exb]").hidden = !c.e;
    $("[data-link]").href = $("[data-cards]").href.replace(/practice-cards\.json.*$/, "") + "questions/" + c.s + "/" + tail;
    flip(false); $("[data-q]").focus({ preventScroll: true });
    var cd = $(".pr__card"); cd.classList.remove("is-in"); void cd.offsetWidth; cd.classList.add("is-in");
  }
  /* Two steps at least 0.6 seconds apart, so that hammering the keys can never make the card flash. */
  var last = 0;
  function calm() { var t = Date.now(); if (t - last < 600) return false; last = t; return true; }
  function flip(on) {
    $("[data-a]").hidden = !on; $("[data-show]").hidden = on; $("[data-miss]").hidden = !on; $("[data-know]").hidden = !on;
    var cd = $(".pr__card"); cd.classList.toggle("is-flip", on); if (on) cd.classList.remove("is-in");
    if (on) $("[data-a]").focus({ preventScroll: true });
  }
  function answer(ok) {
    var c = round[at], m = mark(c.s), k = ok ? Math.min((m ? m[0] : 0) + 1, GAPS.length) : 0;
    marks[c.s] = [k, today() + (ok ? GAPS[k - 1] : 0)]; save();
    if (ok) known++; else missed.push(c);
    at++;
    if (at < round.length) { card(); top0(); } else finish();
  }
  function finish() {
    if (!at) { home(true); return; }
    var i, li, a, ul = $("[data-list]"), count = {}, worst = null;
    start.hidden = true; run.hidden = true; end.hidden = false; clear.hidden = false;
    (window.__tick || function (e, k, s) { e.textContent = k + s; })($("[data-score]"), known, " of " + at + ".");
    $("[data-line]").textContent = missed.length ? (missed.length === 1 ? "One to go over. It will come back in your next round." : "Go over these now. They will come back in your next round.")
      : at < round.length ? "All known so far." : "You knew every one. Now try them without looking at the screen, to a friend.";
    ul.textContent = ""; ul.hidden = !missed.length;
    for (i = 0; i < missed.length; i++) {
      li = document.createElement("li"); a = document.createElement("a"); a.textContent = missed[i].q;
      a.href = $("[data-cards]").href.replace(/practice-cards\.json.*$/, "") + "questions/" + missed[i].s + "/" + tail;
      li.appendChild(a); ul.appendChild(li);
      count[missed[i].c] = (count[missed[i].c] || 0) + 1;
      if (!worst || count[missed[i].c] > count[worst]) worst = missed[i].c;
    }
    var again = $("[data-again]");
    again.textContent = missed.length ? "Repeat the " + (missed.length === 1 ? "one" : missed.length) + " I missed" : "Next round";
    again.onclick = missed.length ? function () { begin(shuffle(missed.slice())); } : function () { begin(deal(topic)); };
    var want = worst || "all"; if (want === "valuation") want = "dcf";
    Array.prototype.forEach.call(box.querySelectorAll("[data-offer]"), function (o) { o.hidden = o.getAttribute("data-offer") !== want; });
    if (window.__count) window.__count("practice", String(at));
    end.focus({ preventScroll: true }); top0();
  }

  box.addEventListener("change", function (e) { if (e.target.name === "topic") { topic = e.target.value; home(); } });
  $("[data-go]").addEventListener("click", function () { begin(deal(topic)); });
  $("[data-missed]").addEventListener("click", function () { begin(deal(topic, true)); });
  $("[data-show]").addEventListener("click", function () { if (calm()) flip(true); });
  $("[data-miss]").addEventListener("click", function () { if (calm()) answer(false); });
  $("[data-know]").addEventListener("click", function () { if (calm()) answer(true); });
  $("[data-stop]").addEventListener("click", finish);
  $("[data-topics]").addEventListener("click", function () { home(true); });
  /* clearing takes two taps on the same button, so a slip costs nothing */
  clear.addEventListener("click", function () {
    if (!clear.classList.contains("is-sure")) { clear.classList.add("is-sure"); clear.textContent = "Tap again to clear everything"; return; }
    marks = {}; try { localStorage.removeItem(KEY); } catch (e) { /* nothing was stored */ }
    clear.classList.remove("is-sure"); clear.textContent = "Clear my marks"; home(true);
  });
  document.addEventListener("keydown", function (e) {
    if (run.hidden || e.ctrlKey || e.metaKey || e.altKey || e.repeat) return;
    var open = !$("[data-a]").hidden, el = document.activeElement;
    if (e.key === " " && open && Date.now() - last < 600) { e.preventDefault(); return; }
    if (e.key === " " && !open && !(el && /^(BUTTON|A|INPUT)$/.test(el.tagName))) { e.preventDefault(); if (calm()) flip(true); }
    else if (open && e.key === "1") { if (calm()) answer(false); }
    else if (open && e.key === "2") { if (calm()) answer(true); }
  });

  fetch($("[data-cards]").href).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (d) {
    cards = d; cards.forEach(function (c) { by[c.s] = 1; });
    marks = load();
    Object.keys(marks).forEach(function (s) { if (!by[s]) delete marks[s]; });
    var m = /^#([a-z]+)$/.exec(location.hash), r = m && names[m[1]] && box.querySelector('input[value="' + m[1] + '"]');
    if (r) { r.checked = true; topic = m[1]; }
    home();
  })["catch"](function () { $("[data-stat]").textContent = "The cards could not load. Reload the page, or read the questions by topic below."; });
})();
