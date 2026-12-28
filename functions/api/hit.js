/* POST /api/hit : add one to a daily total. Always answers 204, so a visitor never notices it, whatever happens. */
import { BOT, clean, ready, today } from "../../functions-lib/count.js";

const done = () => new Response(null, { status: 204, headers: { "cache-control": "no-store" } });

export async function onRequestPost({ request, env }) {
  try {
    if (!env.DB || BOT.test(request.headers.get("user-agent") || "bot")) return done();
    const from = request.headers.get("origin");
    if (from && new URL(from).host !== new URL(request.url).host) return done();
    const text = await request.text();
    if (text.length > 600) return done();
    const h = clean(JSON.parse(text));
    if (!h) return done();
    const add = () => env.DB.prepare(`INSERT INTO hits (day, event, source, campaign, landing, page, item, n) VALUES (?, ?, ?, ?, ?, ?, ?, 1)
      ON CONFLICT (day, event, source, campaign, landing, page, item) DO UPDATE SET n = n + 1`).bind(today(), h.event, h.source, h.campaign, h.landing, h.page, h.item).run();
    try { await add(); } catch (e) { await ready(env.DB); await add(); }
  } catch (e) { /* a lost count is better than a broken page */ }
  return done();
}
