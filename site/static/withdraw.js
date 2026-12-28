/* The online withdrawal form: fill in, check, confirm. The receipt shows only after our server says the withdrawal is stored and the email is on its way. */
(function () {
  "use strict";
  var box = document.querySelector("[data-withdraw]");
  if (!box) return;
  var form = box.querySelector("form"), two = box.querySelector('[data-step="2"]'), three = box.querySelector('[data-step="3"]'), draft = box.hasAttribute("data-draft"), data = {}, receipt = "";
  var FIELDS = [["name", "Name"], ["email", "Email address"], ["product", "Product"], ["order", "Order number"]];
  function go(el) { [form, two, three].forEach(function (x) { x.hidden = x !== el; }); (el === form ? box : el.querySelector("h2")).focus({ preventScroll: true }); box.scrollIntoView({ block: "start" }); }
  function err(el, t) { el.querySelector("[data-e]").textContent = t; }
  function list(dl, rows) {
    dl.textContent = "";
    rows.forEach(function (r) { var d = document.createElement("div"), a = document.createElement("dt"), b = document.createElement("dd"); a.textContent = r[0]; b.textContent = r[1]; d.appendChild(a); d.appendChild(b); dl.appendChild(d); });
  }
  function rows() { return FIELDS.filter(function (f) { return data[f[0]]; }).map(function (f) { return [f[1], data[f[0]]]; }); }
  form.addEventListener("submit", function (e) {
    e.preventDefault(); e.stopPropagation();
    FIELDS.forEach(function (f) { var el = form.elements[f[0]]; data[f[0]] = el.value.trim(); el.removeAttribute("aria-invalid"); });
    var bad = !data.name ? ["name", "Please write your name."] : !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email) ? ["email", "Please check the email address, so our confirmation reaches you."] : !data.product ? ["product", "Please choose what you bought."] : null;
    err(form, bad ? bad[1] : "");
    if (bad) { var el = form.elements[bad[0]]; el.setAttribute("aria-invalid", "true"); el.focus(); return; }
    list(two.querySelector("[data-dl]"), rows()); err(two, ""); go(two);
  });
  two.querySelector("[data-back]").addEventListener("click", function () { go(form); });
  two.querySelector("[data-ok]").addEventListener("click", function () {
    var b = this;
    if (draft) { done({ ref: "W-EXAMPLE", at: new Date().toISOString() }); return; }
    b.disabled = true; b.textContent = "Sending"; err(two, "");
    fetch("/api/withdraw", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(data) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(done)["catch"](function () {
        err(two, "This did not go through, so it does not count yet. Try again, or send the same details to " + box.getAttribute("data-mail") + ". An email is just as valid.");
      }).then(function () { b.disabled = false; b.textContent = "Confirm withdrawal"; });
  });
  function done(r) {
    var when = new Date(r.at).toLocaleString("en-US", { dateStyle: "long", timeStyle: "long" }), all = rows().concat([["Received", when], ["Reference", r.ref]]);
    three.querySelector("[data-h]").textContent = draft ? "This is a preview. Nothing was sent." : "We have your withdrawal.";
    three.querySelector("[data-m]").textContent = draft ? "On the real site this page confirms the withdrawal, and an email with the same details arrives." : "We have also sent this to " + data.email + ". We refund you within 14 days at the latest.";
    list(three.querySelector("[data-dl]"), all);
    receipt = "Withdrawal from a contract with Investment Banking Interviews\n\nI withdraw from my contract for this purchase.\n\n" + all.map(function (x) { return x[0] + ": " + x[1]; }).join("\n") + "\n";
    go(three);
  }
  three.querySelector("[data-save]").addEventListener("click", function () {
    var a = document.createElement("a"), u = URL.createObjectURL(new Blob([receipt], { type: "text/plain" }));
    a.href = u; a.download = "withdrawal-receipt.txt"; document.body.appendChild(a); a.click(); a.parentNode.removeChild(a); setTimeout(function () { URL.revokeObjectURL(u); }, 1000);
  });
})();
