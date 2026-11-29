// novel-pdf: emails the PDF of Surviving the Singularity to whoever paid for it (CT, 2026-11-29).
//
// The Buy button at the end of thecoffeejesus.com/book-sample/ opens a Stripe payment link. When the payment
// clears, Stripe calls this function with a signed checkout.session.completed event (or
// checkout.session.async_payment_succeeded for a payment that clears later). This function:
//   1. checks Stripe's signature with the endpoint's signing secret (from Vault, public.novel_pdf_secret),
//   2. ignores every session that is not this product (metadata product = novel-pdf-v1, set on the payment link),
//   3. records the order in public.novel_pdf_orders,
//   4. emails the PDF from storage (downloads/novel/surviving-the-singularity.pdf) as an attachment through Resend,
//      with a 7-day download link as a backup, and marks the order sent.
// A failure answers 500, so Stripe tries again (for up to three days). Resend's idempotency key and the sent_at
// check keep a retry from sending twice. To replace the book, upload a new file to the same storage path.
// Source and notes: _workbench, business/pdf-sales.md.
import { createClient } from "jsr:@supabase/supabase-js@2";
import { encodeBase64 } from "jsr:@std/encoding@1/base64";

const PRODUCT = "novel-pdf-v1";
const BUCKET = "downloads";
const OBJECT = "novel/surviving-the-singularity.pdf";
const FILENAME = "Surviving-the-Singularity.pdf";
const FROM = "Surviving the Singularity <hello@survivingthesingularity.com>"; // the sender the $5 preorder emails use
const REPLY_TO = "hello@survivingthesingularity.com";
const LINK_SECONDS = 7 * 24 * 60 * 60;
const TOLERANCE_SECONDS = 300;
const EVENTS = new Set(["checkout.session.completed", "checkout.session.async_payment_succeeded"]);

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, {
  auth: { persistSession: false },
});

const json = (body: unknown, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });

async function secret(name: string): Promise<string> {
  const { data, error } = await db.rpc("novel_pdf_secret", { secret_name: name });
  if (error || !data) throw new Error(`secret ${name} is not set`);
  return data as string;
}

const enc = new TextEncoder();
const hex = (buf: ArrayBuffer) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");

function same(a: string, b: string): boolean {
  if (a.length !== b.length) return false;
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return diff === 0;
}

// Stripe-Signature: t=<unix seconds>,v1=<hex HMAC-SHA256 of "t.body" keyed with the whole whsec_ secret>
async function signed(raw: string, header: string, key: string): Promise<boolean> {
  let t = "";
  const v1: string[] = [];
  for (const part of header.split(",")) {
    const at = part.indexOf("=");
    const k = part.slice(0, at).trim();
    const v = part.slice(at + 1).trim();
    if (k === "t") t = v;
    if (k === "v1") v1.push(v);
  }
  if (!/^\d+$/.test(t) || !v1.length) return false;
  if (Math.abs(Date.now() / 1000 - Number(t)) > TOLERANCE_SECONDS) return false;
  const k = await crypto.subtle.importKey("raw", enc.encode(key), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const expected = hex(await crypto.subtle.sign("HMAC", k, enc.encode(`${t}.${raw}`)));
  return v1.some((v) => same(v, expected));
}

async function note(sessionId: string, fields: Record<string, unknown>) {
  const { error } = await db.from("novel_pdf_orders").update(fields).eq("session_id", sessionId);
  if (error) console.error(`[novel-pdf] could not update ${sessionId}: ${error.message}`);
}

function letter(link: string) {
  const text = [
    "Thank you for buying Surviving the Singularity.",
    "",
    "The book is attached to this email as a PDF.",
    "",
    "If the attachment doesn't come through, this link downloads the same file for the next 7 days:",
    link,
    "",
    "Questions about your order? Reply to this email.",
    "",
    "Christopher Tavolazzi",
  ].join("\n");
  const html = `<div style="font-family:Georgia,serif;font-size:17px;line-height:1.6;color:#241912;max-width:560px">
<p>Thank you for buying <em>Surviving the Singularity</em>.</p>
<p>The book is attached to this email as a PDF.</p>
<p>If the attachment doesn't come through, <a href="${link}">this link downloads the same file</a> for the next 7 days.</p>
<p>Questions about your order? Reply to this email.</p>
<p>Christopher Tavolazzi</p>
</div>`;
  return { text, html };
}

Deno.serve(async (req) => {
  if (req.method !== "POST") return json({ error: "POST only" }, 405);
  const raw = await req.text();

  // The live endpoint's signing secret, and the test-mode endpoint's when there is one (Stripe's sandbox, for test
  // purchases with the card 4242 4242 4242 4242). A test event carries livemode false and is recorded that way.
  const whsecs: string[] = [];
  try {
    whsecs.push(await secret("novel_pdf_stripe_webhook_secret"));
  } catch (e) {
    console.error(`[novel-pdf] ${(e as Error).message}`);
    return json({ error: "not configured" }, 503);
  }
  try {
    whsecs.push(await secret("novel_pdf_stripe_webhook_secret_test"));
  } catch (_) { /* no test endpoint */ }
  const header = req.headers.get("stripe-signature") ?? "";
  let good = false;
  for (const key of whsecs) if (await signed(raw, header, key)) { good = true; break; }
  if (!good) return json({ error: "bad signature" }, 400);

  const event = JSON.parse(raw);
  if (!EVENTS.has(event.type)) return json({ received: true, ignored: event.type });
  const s = event.data?.object ?? {};
  if (s.mode !== "payment" || s.metadata?.product !== PRODUCT) return json({ received: true, ignored: "another product" });
  if (s.payment_status !== "paid") return json({ received: true, waiting: s.payment_status });

  const email: string | null = s.customer_details?.email ?? s.customer_email ?? null;
  const { error: insertError } = await db.from("novel_pdf_orders").upsert({
    session_id: s.id,
    email,
    amount_total: s.amount_total ?? null,
    currency: s.currency ?? null,
    livemode: Boolean(event.livemode),
    payment_link: typeof s.payment_link === "string" ? s.payment_link : null,
    pdf_object: `${BUCKET}/${OBJECT}`,
  }, { onConflict: "session_id", ignoreDuplicates: true });
  if (insertError) {
    console.error(`[novel-pdf] could not record ${s.id}: ${insertError.message}`);
    return json({ error: "could not record the order" }, 500);
  }
  const { data: order, error: readError } = await db.from("novel_pdf_orders")
    .select("sent_at, attempts").eq("session_id", s.id).single();
  if (readError || !order) return json({ error: "could not read the order" }, 500);
  if (order.sent_at) return json({ received: true, already_sent: true });
  if (!email) {
    await note(s.id, { last_error: "paid, but Stripe gave no email address" });
    console.error(`[novel-pdf] paid session ${s.id} has no email address; recorded, not sent`);
    return json({ received: true, sent: false });
  }

  try {
    const resendKey = await secret("novel_pdf_resend_key");
    const file = await db.storage.from(BUCKET).download(OBJECT);
    if (file.error || !file.data) throw new Error(`could not read the PDF: ${file.error?.message ?? "empty"}`);
    const pdf = encodeBase64(new Uint8Array(await file.data.arrayBuffer()));
    const link = await db.storage.from(BUCKET).createSignedUrl(OBJECT, LINK_SECONDS, { download: FILENAME });
    if (link.error || !link.data) throw new Error(`could not make the download link: ${link.error?.message ?? "empty"}`);
    const { text, html } = letter(link.data.signedUrl);

    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${resendKey}`,
        "Content-Type": "application/json",
        "Idempotency-Key": `novel-pdf/${s.id}`,
      },
      body: JSON.stringify({
        from: FROM,
        to: [email],
        reply_to: REPLY_TO,
        subject: "Your copy of Surviving the Singularity",
        text,
        html,
        attachments: [{ filename: FILENAME, content: pdf }],
        tags: [{ name: "product", value: "novel-pdf" }],
      }),
    });
    const body = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(`Resend answered ${res.status}: ${JSON.stringify(body).slice(0, 300)}`);

    await note(s.id, { sent_at: new Date().toISOString(), resend_id: body.id ?? null, last_error: null, attempts: (order.attempts ?? 0) + 1 });
    return json({ received: true, sent: true });
  } catch (e) {
    const message = (e as Error).message;
    console.error(`[novel-pdf] ${s.id}: ${message}`);
    await note(s.id, { last_error: message.slice(0, 500), attempts: (order.attempts ?? 0) + 1 });
    return json({ error: "delivery failed; Stripe will retry" }, 500);
  }
});
