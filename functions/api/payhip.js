/* POST /api/payhip : Payhip calls this when someone buys or gets a refund (Payhip > Settings > Developer > Webhooks).
   Payhip signs with sha256(API key): https://help.payhip.com/article/115-webhooks . Kept: order id, day, amount, products. Not the name, email or IP. */
import { ready, same, sha256, today } from "../../functions-lib/count.js";

export async function onRequestPost({ request, env }) {
  if (!env.DB || !env.PAYHIP_API_KEY) return new Response("not set up", { status: 503 });
  let b;
  try { b = await request.json(); } catch (e) { return new Response("bad request", { status: 400 }); }
  if (!b || !(await same(b.signature || "", await sha256(env.PAYHIP_API_KEY)))) return new Response("no", { status: 401 });
  if (!["paid", "refunded"].includes(b.type) || !b.id) return new Response("ignored", { status: 200 });
  await ready(env.DB);
  if (b.type === "refunded") {
    await env.DB.prepare("UPDATE sales SET refunded = 1 WHERE id = ?").bind(String(b.id)).run();
    return new Response("ok");
  }
  const items = (Array.isArray(b.items) ? b.items : []).map((i) => String(i.product_name || "").slice(0, 120));
  const up = (b.items || []).some((i) => i.used_upgrade_discount) ? 1 : 0;
  const day = /^\d{9,11}$/.test(String(b.date)) ? today(new Date(Number(b.date) * 1000)) : today();
  await env.DB.prepare("INSERT OR IGNORE INTO sales (id, day, currency, cents, items, upgrade) VALUES (?, ?, ?, ?, ?, ?)")
    .bind(String(b.id).slice(0, 80), day, String(b.currency || "USD").slice(0, 3).toUpperCase(), Math.round(Number(b.price) || 0), JSON.stringify(items), up).run();
  return new Response("ok");
}
