// site-event: anonymous counts for thecoffeejesus.com (CT, 2026-11-29).
//
// The site posts {"e": "buy_tap", "d": "end"} when something countable happens. This function adds one to today's
// row for that event and detail in public.site_event_counts. It stores no visitor, no IP address, no cookie and no id:
// only the number. Events and details outside the lists below are dropped. Source: survivingthesingularity,
// sql/edge-functions/site-event/; notes: _workbench, business/site-counts.md.
import { createClient } from "jsr:@supabase/supabase-js@2";

const ORIGINS = new Set(["https://thecoffeejesus.com", "https://www.thecoffeejesus.com"]);
const EVENTS = new Set(["view", "card_pick", "card_draw", "buy_tap", "quote_send", "share", "signup"]);
const DETAIL = /^[a-z0-9-]{0,40}$/;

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
  if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors(origin) });
  if (req.method !== "POST") return new Response(null, { status: 405, headers: cors(origin) });
  if (origin && !ORIGINS.has(origin)) return new Response(null, { status: 204, headers: cors(origin) });
  try {
    const body = JSON.parse((await req.text()).slice(0, 300));
    const e = String(body.e ?? "");
    const d = String(body.d ?? "");
    if (EVENTS.has(e) && DETAIL.test(d)) {
      const { error } = await db.rpc("site_count", { e, d });
      if (error) console.error(`[site-event] ${error.message}`);
    }
  } catch (_) { /* not ours: dropped */ }
  return new Response(null, { status: 204, headers: cors(origin) });
});
