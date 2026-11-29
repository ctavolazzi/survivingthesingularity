-- Since 2026-11-29 these live in the project tcj-tracking (organization StS-book), applied there as one migration,
-- site_tracking. The copies in StS-redux are no longer written to.
-- 019: anonymous counts for thecoffeejesus.com (CT, 2026-11-29). Applied to StS-redux on 2026-11-29 through the
-- Supabase connector (migration name site_event_counts). One row per day, event and detail, holding only a number. No
-- visitor, no IP address, no id of any kind. Written only by the edge function site-event (sql/edge-functions/site-event).
create table if not exists public.site_event_counts (
  day    date not null default (now() at time zone 'America/Los_Angeles')::date,
  event  text not null,
  detail text not null default '',
  n      integer not null default 0,
  primary key (day, event, detail)
);
comment on table public.site_event_counts is 'Anonymous daily counts from thecoffeejesus.com (views, card picks, buy taps, sends). No personal data.';
alter table public.site_event_counts enable row level security;
revoke all on public.site_event_counts from anon, authenticated;

create or replace function public.site_count(e text, d text)
returns void language sql security definer set search_path = '' as $$
  insert into public.site_event_counts (day, event, detail, n)
  values ((now() at time zone 'America/Los_Angeles')::date, e, coalesce(d, ''), 1)
  on conflict (day, event, detail) do update set n = public.site_event_counts.n + 1
$$;
revoke all on function public.site_count(text, text) from public, anon, authenticated;
grant execute on function public.site_count(text, text) to service_role;
