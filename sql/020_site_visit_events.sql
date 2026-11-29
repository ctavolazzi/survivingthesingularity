-- Since 2026-11-29 these live in the project tcj-tracking (organization StS-book), applied there as one migration,
-- site_tracking. The copies in StS-redux are no longer written to.
-- 020: what each visit to thecoffeejesus.com did, in order (CT, 2026-11-29: "where did they scroll to? What did they
-- click? What did they actually do?"). Applied to StS-redux on 2026-11-29 through the Supabase connector (migration
-- name site_visit_events). One row per thing done. "visit" is a random number made in the open tab and never saved on
-- the device; no IP address, no cookie, no account. Written only by the edge function site-event.
create table if not exists public.site_visit_events (
  id     bigint generated always as identity primary key,
  at     timestamptz not null default now(),
  visit  text not null,
  seq    smallint not null,
  ms     integer not null,
  page   text not null default '',
  event  text not null,
  detail text not null default '',
  ref    text not null default '',
  wide   boolean,
  test   boolean not null default false,
  unique (visit, seq)
);
comment on table public.site_visit_events is 'What each visit to thecoffeejesus.com did, in order. visit is a random per-tab number, not stored on the device. No IP address, no cookie, no personal data.';
create index if not exists site_visit_events_at on public.site_visit_events (at);
alter table public.site_visit_events enable row level security;
revoke all on public.site_visit_events from anon, authenticated;

-- One row in, unless the day is already full (a ceiling so nothing can fill the free database).
create or replace function public.site_visit_log(v text, s integer, t integer, p text, e text, d text, r text, w boolean, x boolean)
returns void language plpgsql security definer set search_path = '' as $$
begin
  if (select count(*) from public.site_visit_events where at > now() - interval '1 day') >= 50000 then return; end if;
  insert into public.site_visit_events (visit, seq, ms, page, event, detail, ref, wide, test)
  values (v, s, t, coalesce(p, ''), e, coalesce(d, ''), coalesce(r, ''), w, coalesce(x, false))
  on conflict (visit, seq) do nothing;
end $$;
revoke all on function public.site_visit_log(text, integer, integer, text, text, text, text, boolean, boolean) from public, anon, authenticated;
grant execute on function public.site_visit_log(text, integer, integer, text, text, text, text, boolean, boolean) to service_role;
