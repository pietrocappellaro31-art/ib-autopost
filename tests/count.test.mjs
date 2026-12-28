/* node tests/count.test.mjs : runs the real functions against an in-memory SQLite database shaped like Cloudflare D1. */
import assert from "node:assert/strict";
import { DatabaseSync } from "node:sqlite";
import { onRequestPost as hit } from "../functions/api/hit.js";
import { onRequestPost as payhip } from "../functions/api/payhip.js";
import { onRequestGet as numbers } from "../functions/numbers.js";
import { sha256 } from "../functions-lib/count.js";

const sql = new DatabaseSync(":memory:");
const DB = { prepare(q) { const st = (b) => ({ bind: (...x) => st(x), run: async () => sql.prepare(q).run(...b), all: async () => ({ results: sql.prepare(q).all(...b) }) }); return st([]); } };
const env = { DB, PAYHIP_API_KEY: "test-key", NUMBERS_PASSWORD: "right horse" };
const U = "https://site.example";
const send = (b, h = {}) => hit({ env, request: new Request(U + "/api/hit", { method: "POST", body: typeof b === "string" ? b : JSON.stringify(b), headers: { "user-agent": "Mozilla/5.0", origin: U, ...h } }) });
const rows = () => sql.prepare("SELECT * FROM hits").all();
const total = () => rows().reduce((s, r) => s + r.n, 0);

const v = { e: "visit", p: "/questions/walk-me-through-a-dcf/", s: "instagram", c: "reel-walk-me-through-a-dcf", l: "/links/" };
await send(v); await send(v);
assert.equal(rows().length, 1); assert.equal(rows()[0].n, 2);
await send({ ...v, e: "lead", i: "dcf" }); await send({ ...v, e: "buy", i: "tech-400" }); await send({ ...v, e: "order" }); await send({ ...v, e: "view" });
assert.equal(total(), 6);
/* junk, bots, other sites and big bodies never reach the database */
for (const [b, h] of [["{", {}], [{ e: "drop", p: "/" }, {}], [{ e: "view", p: "https://x.y" }, {}], [v, { "user-agent": "Googlebot" }], [v, { origin: "https://evil.example" }], [{ ...v, x: "y".repeat(700) }, {}]])
  assert.equal((await send(b, h)).status, 204);
assert.equal(total(), 6);
await send({ e: "view", p: "/", s: "<script>", c: "a b", i: "me@example.com" });
const last = rows().find((r) => r.page === "/"); assert.deepEqual([last.source, last.campaign, last.item], ["direct", "", ""]);
assert.deepEqual(Object.keys(last).sort(), ["campaign", "day", "event", "item", "landing", "n", "page", "source"]);
assert.equal((await hit({ env: {}, request: new Request(U, { method: "POST", body: "{}" }) })).status, 204);

const sig = await sha256("test-key"), now = Math.floor(Date.now() / 1000);
const pay = (b, e = env) => payhip({ env: e, request: new Request(U + "/api/payhip", { method: "POST", body: JSON.stringify(b) }) });
const order = { id: "o1", type: "paid", signature: sig, price: 6900, currency: "USD", date: now, email: "buyer@example.com", ip_address: "1.2.3.4", items: [{ product_name: "All-access <bundle>" }] };
assert.equal((await pay({ ...order, signature: "x" })).status, 401);
assert.equal((await pay(order, { DB })).status, 503);
await pay(order); await pay(order);                                   // Payhip may send the same order twice
await pay({ ...order, id: "o2", price: 2400, items: [{ product_name: "Playbook" }] });
await pay({ ...order, id: "o2", type: "refunded" });
const s = sql.prepare("SELECT * FROM sales ORDER BY id").all();
assert.equal(s.length, 2); assert.equal(s[1].refunded, 1);
assert.ok(!JSON.stringify(s).includes("buyer@") && !JSON.stringify(s).includes("1.2.3.4"));

const get = (pw, e = env, q = "") => numbers({ env: e, request: new Request(U + "/numbers" + q, { headers: pw ? { authorization: "Basic " + btoa("me:" + pw) } : {} }) });
assert.equal((await get()).status, 401); assert.equal((await get("wrong")).status, 401); assert.equal((await get("x", { DB })).status, 404);
const r = await get("right horse", env, "?days=30"), page = await r.text();
assert.equal(r.status, 200); assert.match(r.headers.get("x-robots-tag"), /noindex/);
assert.ok(page.includes("$69.00") && !page.includes("$93.00") && page.includes("1 refunded"));
assert.ok(page.includes("reel-walk-me-through-a-dcf") && page.includes("All-access &lt;bundle&gt;") && !page.includes("<bundle>"));
if (process.argv[2]) (await import("node:fs")).writeFileSync(process.argv[2], page);
/* a Reel tapped on the links page shows as a visit to that Reel without adding to the visits total */
await send({ ...v, e: "reel", c: "reel-only-taps" });
const again = await (await get("right horse")).text();
assert.match(again, /reel-only-taps<\/td><td>1</); assert.match(again, /<b>2<\/b><span>Visits/);
console.log("count: all checks passed");
