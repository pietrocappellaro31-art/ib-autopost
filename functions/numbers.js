/* GET /numbers : the private numbers page. Password only (NUMBERS_PASSWORD in Cloudflare); without one set, it stays shut. */
import { ready, same, today } from "../functions-lib/count.js";

const E = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const HEAD = { "cache-control": "no-store", "x-robots-tag": "noindex, nofollow", "referrer-policy": "no-referrer", "x-frame-options": "DENY" };
const n0 = (n) => Number(n || 0).toLocaleString("en-US");
const usd = (c) => "$" + (Number(c || 0) / 100).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const pct = (a, b) => (b ? ((a / b) * 100).toFixed(1) + "%" : "");

export async function onRequestGet({ request, env }) {
  if (!env.NUMBERS_PASSWORD || !env.DB) return new Response("Not found", { status: 404, headers: HEAD });
  const m = /^Basic (.+)$/.exec(request.headers.get("authorization") || "");
  let pass = "";
  try { pass = m ? new TextDecoder().decode(Uint8Array.from(atob(m[1]), (c) => c.charCodeAt(0))).split(":").slice(1).join(":") : ""; } catch (e) { /* wrong shape: no entry */ }
  if (!(await same(pass, env.NUMBERS_PASSWORD))) return new Response("Password needed", { status: 401, headers: { ...HEAD, "www-authenticate": 'Basic realm="Numbers"' } });
  await ready(env.DB);
  const days = [7, 30, 90, 365].includes(+new URL(request.url).searchParams.get("days")) ? +new URL(request.url).searchParams.get("days") : 30;
  const since = today(new Date(Date.now() - (days - 1) * 864e5));
  const all = async (sql, ...b) => (await env.DB.prepare(sql).bind(...b).all()).results;
  const F = `SUM(CASE WHEN event='visit' THEN n ELSE 0 END) visits, SUM(CASE WHEN event='lead' THEN n ELSE 0 END) leads,
    SUM(CASE WHEN event='buy' THEN n ELSE 0 END) buys, SUM(CASE WHEN event='order' THEN n ELSE 0 END) orders`;
  const by = (cols, where = "", f = F) => all(`SELECT ${cols}, ${f} FROM hits WHERE day >= ? ${where} GROUP BY ${cols} HAVING visits + leads + buys + orders > 0 ORDER BY orders DESC, buys DESC, leads DESC, visits DESC LIMIT 40`, since);
  const [tot, src, reel, land, page, buyp, sales, sold] = await Promise.all([
    all(`SELECT ${F}, SUM(CASE WHEN event='view' THEN n ELSE 0 END) views, SUM(CASE WHEN event='quiz' THEN n ELSE 0 END) quiz, SUM(CASE WHEN event='share' THEN n ELSE 0 END) shares, SUM(CASE WHEN event='plan' THEN n ELSE 0 END) plans FROM hits WHERE day >= ?`, since),
    by("source"), by("campaign", "AND campaign <> ''", F.replace("event='visit'", "event IN ('visit','reel')")), by("landing"),
    all("SELECT page, SUM(n) n FROM hits WHERE day >= ? AND event='view' GROUP BY page ORDER BY n DESC LIMIT 25", since),
    all("SELECT page, item, SUM(n) n FROM hits WHERE day >= ? AND event='buy' GROUP BY page, item ORDER BY n DESC LIMIT 25", since),
    all("SELECT currency, COUNT(*) n, SUM(cents) cents, SUM(refunded) back, SUM(CASE WHEN refunded=1 THEN cents ELSE 0 END) backc, SUM(upgrade) up FROM sales WHERE day >= ? GROUP BY currency", since),
    all("SELECT items, COUNT(*) n, SUM(cents) cents FROM sales WHERE day >= ? AND refunded=0 AND currency='USD' GROUP BY items ORDER BY cents DESC LIMIT 15", since)]);
  const t = tot[0] || {}, us = sales.find((s) => s.currency === "USD") || {};
  const other = sales.filter((s) => s.currency !== "USD").map((s) => `${n0(s.n)} in ${E(s.currency)}`).join(", ");
  const table = (title, note, head, rows) => `<section><h2>${title}</h2><p>${note}</p>${rows.length ? `<div class="t"><table><tr>${head.map((h) => `<th>${h}</th>`).join("")}</tr>${rows.map((r) => `<tr>${r.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("")}</table></div>` : '<p class="none">Nothing yet.</p>'}</section>`;
  const funnel = (rows, k) => rows.map((r) => [E(r[k]), n0(r.visits), n0(r.leads), pct(r.leads, r.visits), n0(r.buys), n0(r.orders)]);
  const FH = ["Visits", "Guide sign-ups", "Rate", "Buy taps", "Orders seen"];
  const card = (k, v, s = "") => `<div class="c"><b>${v}</b><span>${k}</span>${s ? `<small>${s}</small>` : ""}</div>`;
  const html = `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Numbers</title><style>
*{box-sizing:border-box}body{margin:0;background:#F5F5F7;color:#1D1D1F;font:400 17px/1.5 -apple-system,system-ui,sans-serif}main{max-width:1000px;margin:0 auto;padding:28px 20px 80px}h1{font-size:34px;letter-spacing:-.02em;margin:0 0 6px}h2{font-size:22px;margin:0 0 4px}p{margin:0 0 14px;color:#6E6E73;font-size:15px}
nav a{display:inline-block;padding:9px 16px;margin:8px 6px 18px 0;border-radius:99px;background:#fff;color:#1D1D1F;text-decoration:none;font-size:15px}nav a.on{background:#1D1D1F;color:#fff}.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}.c,section{background:#fff;border-radius:18px;padding:18px}.c b{display:block;font-size:28px;letter-spacing:-.02em}.c span{font-size:15px;color:#424245}.c small{display:block;color:#6E6E73;font-size:13px}
section{margin-top:16px}.t{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:15px;font-variant-numeric:tabular-nums}th{font-weight:600;color:#6E6E73}th,td{padding:9px 10px 9px 0;text-align:right;border-top:1px solid #E5E5EA;white-space:nowrap}th:first-child,td:first-child{text-align:left;white-space:normal;word-break:break-word;min-width:150px}.none{margin:0}</style></head><body><main>
<h1>Numbers</h1><p>Last ${days} days, since ${E(since)}. Only people with the password see this page.</p>
<nav>${[7, 30, 90, 365].map((d) => `<a href="?days=${d}"${d === days ? ' class="on"' : ""}>${d} days</a>`).join("")}</nav>
<div class="g">${card("Sales, before fees", usd((us.cents || 0) - (us.backc || 0)), other ? "plus " + other : "")}${card("Orders", n0((us.n || 0) - (us.back || 0)), us.back ? n0(us.back) + " refunded" : "")}${card("Visits", n0(t.visits))}${card("Pages read", n0(t.views))}${card("Guide sign-ups", n0(t.leads), pct(t.leads, t.visits))}${card("Buy taps", n0(t.buys))}${card("Quizzes finished", n0(t.quiz), n0(t.shares) + " shared")}${card("Plans dated", n0(t.plans))}</div>
${table("Where they came from", "The site or app that sent them. Instagram and shared quiz scores name themselves.", ["Source", ...FH], funnel(src, "source"))}
${table("Which Reels and links", "Reels are named after the question they lead to, starting with reel-. For those, a visit is a tap on that Reel on our links page.", ["Reel or link", ...FH], funnel(reel, "campaign"))}
${table("First page they saw", "Pages at the top bring in the people who sign up and buy.", ["First page", ...FH], funnel(land, "landing"))}
${table("What sells", "From Payhip, so these are exact. Refunds are taken out.", ["Product", "Orders", "Sales"], sold.map((r) => { let i = []; try { i = JSON.parse(r.items); } catch (e) { /* keep empty */ } return [E(i.join(" + ") || "Unnamed"), n0(r.n), usd(r.cents)]; }))}
${table("Buy taps by page", "The page they were on when they tapped Buy.", ["Page", "Product", "Taps"], buyp.map((r) => [E(r.page), E(r.item), n0(r.n)]))}
${table("Most read pages", "Every page view.", ["Page", "Views"], page.map((r) => [E(r.page), n0(r.n)]))}
<section><h2>How to read this</h2><p style="margin:0">Payhip does not say which link a buyer came from. "Orders seen" counts buyers whose browser came back to our thank-you page in the same tab, so it is lower than the real number of orders. Use it to compare Reels and pages, and use the sales figures for money.</p></section></main></body></html>`;
  return new Response(html, { headers: { ...HEAD, "content-type": "text/html; charset=utf-8", "content-security-policy": "default-src 'none'; style-src 'unsafe-inline'" } });
}
