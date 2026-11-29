// A whole test purchase of the novel's PDF in Stripe's test mode: open the TEST payment link, pay with Stripe's
// test card, and land on the thank-you page. No real money. Usage: node buytest.js [screenshot dir]
const { chromium } = require('playwright');
const LINK = 'https://buy.stripe.com/test_bJefZg6mn8C5ahj8kLbfO01';
(async () => {
  const out = process.argv[2] || '.';
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 420, height: 900 } });
  await p.goto(LINK, { waitUntil: 'load' });
  await p.waitForSelector('#email', { timeout: 30000 });
  await p.fill('#email', 'delivered@resend.dev');
  await p.fill('#cardNumber', '4242 4242 4242 4242');
  await p.fill('#cardExpiry', '12 / 34');
  await p.fill('#cardCvc', '123');
  if (await p.locator('#billingName').count()) await p.fill('#billingName', 'Pipeline Test');
  if (await p.locator('#billingCountry').count()) await p.selectOption('#billingCountry', 'US').catch(() => {});
  if (await p.locator('#billingPostalCode').count()) await p.fill('#billingPostalCode', '95816');
  const save = p.locator('#enableStripePass');
  if (await save.count() && await save.isChecked().catch(() => false)) await save.uncheck().catch(() => {});
  await p.screenshot({ path: out + '/buy-1-filled.png' });
  await p.click('button[type="submit"]');
  await p.waitForURL(/thecoffeejesus\.com\/thanks/, { timeout: 60000 });
  await p.waitForLoadState('networkidle');
  await p.screenshot({ path: out + '/buy-2-thanks.png' });
  console.log('paid; landed on', p.url().split('?')[0]);
  await b.close();
})().catch(async (e) => { console.error('FAILED', e.message.split('\n')[0]); process.exit(1); });
