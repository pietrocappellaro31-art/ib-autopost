/* Shared by the counter, the Payhip receiver and the private numbers page. Needs one D1 database bound as DB.
   What is kept: daily totals. Never an IP address, a browser string, a cookie, an email or anything that points to one person. */
export const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS hits (day TEXT, event TEXT, source TEXT, campaign TEXT, landing TEXT, page TEXT, item TEXT, n INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (day, event, source, campaign, landing, page, item)) WITHOUT ROWID`,
  `CREATE TABLE IF NOT EXISTS sales (id TEXT PRIMARY KEY, day TEXT, currency TEXT, cents INTEGER, items TEXT, upgrade INTEGER, refunded INTEGER NOT NULL DEFAULT 0) WITHOUT ROWID`,
];
export async function ready(db) { for (const s of SCHEMA) await db.prepare(s).run(); }

export const EVENTS = ["visit", "view", "reel", "quiz", "practice", "share", "plan", "lead", "buy", "order"];
const slug = (v, max = 60) => (typeof v === "string" && new RegExp(`^[\\w-]{1,${max}}$`).test(v) ? v.toLowerCase() : "");
const path = (v) => (typeof v === "string" && /^\/[\w\-/]{0,120}$/.test(v) ? v : "");

/* Only known shapes get through; anything else is dropped, never stored. */
export function clean(b) {
  if (!b || typeof b !== "object" || !EVENTS.includes(b.e)) return null;
  const page = path(b.p);
  if (!page) return null;
  return { event: b.e, source: slug(b.s, 40) || "direct", campaign: slug(b.c, 80), landing: path(b.l) || page, page, item: slug(b.i, 80) };
}
export const today = (d = new Date()) => d.toISOString().slice(0, 10);
export const BOT = /bot|crawl|spider|slurp|preview|headless|lighthouse|facebookexternalhit|monitor|curl|wget|python/i;

export async function same(a, b) {
  const h = async (x) => new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(String(x))));
  const [x, y] = [await h(a), await h(b)];
  let d = 0;
  for (let i = 0; i < x.length; i++) d |= x[i] ^ y[i];
  return d === 0;
}
export async function sha256(s) {
  return [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)))].map((b) => b.toString(16).padStart(2, "0")).join("");
}
