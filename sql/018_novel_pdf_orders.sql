-- 018: PDF sales of the novel (CT, 2026-11-29). Applied to StS-redux on 2026-11-29 through the Supabase connector
-- (migration name novel_pdf_orders). Separate from the $5 preorder: its own table, its own Stripe payment link
-- (metadata product = novel-pdf-v1), its own edge function (sql/edge-functions/novel-pdf, deployed as novel-pdf). The preorder webhook
-- ignores these sessions (isPreorderSession checks product = early-access-bundle-v1).
--
-- The function's two keys live in Vault, never in this repository:
--   novel_pdf_stripe_webhook_secret  the signing secret of the Stripe webhook endpoint that calls the function
--   novel_pdf_resend_key             a Resend key that can only send from survivingthesingularity.com
-- Set or replace one with: select vault.update_secret((select id from vault.secrets where name = '<name>'), '<value>');
-- The PDF itself is in Storage: downloads/novel/surviving-the-singularity.pdf (private bucket).
create table if not exists public.novel_pdf_orders (
  session_id   text primary key,
  email        text,
  amount_total integer,
  currency     text,
  livemode     boolean not null,
  payment_link text,
  created_at   timestamptz not null default now(),
  attempts     integer not null default 0,
  last_error   text,
  sent_at      timestamptz,
  resend_id    text,
  pdf_object   text
);
comment on table public.novel_pdf_orders is 'One row per paid Stripe checkout for the novel PDF. Written only by the novel-pdf edge function (service role).';
alter table public.novel_pdf_orders enable row level security;
revoke all on public.novel_pdf_orders from anon, authenticated;

create or replace function public.novel_pdf_secret(secret_name text)
returns text
language sql
security definer
set search_path = ''
as $$
  select decrypted_secret from vault.decrypted_secrets
  where name = secret_name and name like 'novel\_pdf\_%'
$$;
revoke all on function public.novel_pdf_secret(text) from public, anon, authenticated;
grant execute on function public.novel_pdf_secret(text) to service_role;
