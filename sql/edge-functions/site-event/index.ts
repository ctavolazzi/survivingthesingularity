// site-event: counts and the visit log for thecoffeejesus.com (CT, 2026-11-29).
//
// The site posts {"e": "buy_tap", "d": "end", "v": "<visit>", "s": 3, "t": 41200, "p": "sample"} when something
// happens. This function does two things with it:
//   1. adds one to today's row for that event and detail in public.site_event_counts (the daily totals);
//   2. adds one row to public.site_visit_events: what one visit did, in order (CT: "where did they scroll to? What
//      did they click? What did they actually do?"). "v" is a random number made in the open tab; it is never saved
//      on the device, so a visit cannot be tied to a person or to another visit.
// It stores no IP address, no cookie and no account. Robots are kept out three ways: the site sends nothing until a
// person has touched, typed or moved the pointer (and never from an automated browser); a request must come from the
// site itself (Origin); and anything that calls itself a bot is dropped here. Events and details outside the lists
// below are dropped. Source: survivingthesingularity, sql/edge-functions/site-event/; notes: _workbench,
// business/site-counts.md.
import { createClient } from "jsr:@supabase/supabase-js@2";

const ORIGINS = new Set(["https://thecoffeejesus.com", "https://www.thecoffeejesus.com"]);
// counted in the daily totals
const COUNTED = new Set(["view", "card_pick", "card_draw", "buy_tap", "quote_send", "share", "signup"]);
// kept in the visit log
const LOGGED = new Set([...COUNTED, "reach", "scroll", "tap", "reveal", "leave"]);
const DETAIL = /^[a-z0-9-]{0,40}$/;
const VISIT = /^[a-f0-9]{16}$/;
const PAGE = /^[a-z0-9-]{0,20}$/;
const REF = /^[a-z0-9./-]{0,80}$/;
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|preview|monitor|scan|fetch|curl|wget|python|java\/|go-http|axios|node|phantom|selenium|puppeteer|playwright/i;
const MAX_SEQ = 120;
const MAX_MS = 6 * 60 * 60 * 1000;

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, {
  auth: { persistSession: false },
});

function cors(origin: string | null): HeadersInit {
  return {
    "Access-Control-Allow-Origin": origin && ORIGINS.has(origin) ? origin : "https://thecoffeejesus.com",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "content-type",
    "Vary": "Origin",
  };
}

Deno.serve(async (req) => {
  const origin = req.headers.get("origin");
  const done = () => new Response(null, { status: 204, headers: cors(origin) });
  if (req.method === "OPTIONS") return done();
  if (req.method !== "POST") return new Response(null, { status: 405, headers: cors(origin) });
  // a browser on the site always says where it is posting from; anything else is not a reader
  if (!origin || !ORIGINS.has(origin)) return done();
  const ua = req.headers.get("user-agent") ?? "";
  if (ua.length < 20 || BOT.test(ua)) return done();
  try {
    const body = JSON.parse((await req.text()).slice(0, 400));
    const e = String(body.e ?? "");
    const d = String(body.d ?? "");
    if (!DETAIL.test(d)) return done();
    if (COUNTED.has(e)) {
      const { error } = await db.rpc("site_count", { e, d });
      if (error) console.error(`[site-event] ${error.message}`);
    }
    const v = String(body.v ?? "");
    const s = Number(body.s);
    const t = Number(body.t);
    const p = String(body.p ?? "");
    const r = String(body.r ?? "");
    if (LOGGED.has(e) && VISIT.test(v) && Number.isInteger(s) && s >= 1 && s <= MAX_SEQ &&
        Number.isInteger(t) && t >= 0 && t <= MAX_MS && PAGE.test(p) && REF.test(r)) {
      const { error } = await db.rpc("site_visit_log", {
        v, s, t, p, e, d, r, w: typeof body.w === "boolean" ? body.w : null, x: body.x === true,
      });
      if (error) console.error(`[site-event] ${error.message}`);
    }
  } catch (_) { /* not ours: dropped */ }
  return done();
});
