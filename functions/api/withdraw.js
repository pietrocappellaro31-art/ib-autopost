/* POST /api/withdraw : the online withdrawal function (EU Directive 2023/2673, art. 54-bis of the Italian Consumer Code).
   Hands the statement to the seller's Google Apps Script (docs/website/withdraw.md), which writes it down and emails the receipt to the buyer.
   Says "received" only when the script has confirmed both. Needs WITHDRAW_HOOK (the script's address) and WITHDRAW_KEY (a shared secret). */
const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });
const text = (v, max) => (typeof v === "string" ? v.replace(/[\u0000-\u001f\u007f]+/g, " ").trim().slice(0, max) : "");

export async function onRequestPost({ request, env }) {
  if (!env.WITHDRAW_HOOK || !env.WITHDRAW_KEY) return json({ error: "not set up" }, 503);
  const from = request.headers.get("origin");
  if (from && from !== new URL(request.url).origin) return json({ error: "origin" }, 403);
  let b;
  try { const t = await request.text(); if (t.length > 2000) throw 0; b = JSON.parse(t); } catch (e) { return json({ error: "body" }, 400); }
  const w = { name: text(b?.name, 120), email: text(b?.email, 160), product: text(b?.product, 120), order: text(b?.order, 80) };
  if (!w.name || !w.product || !/^[^\s@<>,;"]+@[^\s@<>,;"]+\.[^\s@<>,;"]+$/.test(w.email)) return json({ error: "fields" }, 400);
  const at = new Date().toISOString(), ref = "W-" + at.slice(0, 10).replace(/-/g, "") + "-" + crypto.randomUUID().slice(0, 6).toUpperCase();
  try {
    const r = await fetch(env.WITHDRAW_HOOK, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ key: env.WITHDRAW_KEY, at, ref, ...w }) });
    const a = await r.json();
    if (!r.ok || a.ok !== true) throw new Error("hook");
  } catch (e) { return json({ error: "not stored" }, 502); }
  return json({ ref, at });
}
