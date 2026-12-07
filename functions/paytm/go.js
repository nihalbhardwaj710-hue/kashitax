// Opens Paytm's payment page for an order created by the Supabase function "paytm".
// Only the order id and Paytm's one-time payment token travel in the link (no personal data).
const HOSTS = { s: 'https://securestage.paytmpayments.com', p: 'https://secure.paytmpayments.com' };
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export async function onRequestGet({ request }) {
  const q = new URL(request.url).searchParams;
  const m = q.get('m') || '', o = q.get('o') || '', t = q.get('t') || '', e = q.get('e') || '';
  if (!/^[A-Za-z0-9]{10,30}$/.test(m) || !/^KT[0-9]+_[a-z0-9]+$/.test(o) || !/^[A-Za-z0-9]{10,100}$/.test(t) || !HOSTS[e]) {
    return new Response('Bad payment link', { status: 400 });
  }
  const action = `${HOSTS[e]}/theia/api/v1/showPaymentPage?mid=${encodeURIComponent(m)}&orderId=${encodeURIComponent(o)}`;
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Opening Paytm…</title><meta name="robots" content="noindex">
<style>body{font:16px system-ui,sans-serif;color:#0b1b3f;display:grid;place-items:center;min-height:90vh;margin:0;text-align:center}
.s{width:34px;height:34px;border:3px solid #dbe4ff;border-top-color:#1f5eff;border-radius:50%;margin:0 auto 14px;animation:r 1s linear infinite}
@keyframes r{to{transform:rotate(360deg)}}button{margin-top:16px;font:600 15px system-ui;background:#1f5eff;color:#fff;border:0;border-radius:10px;padding:12px 22px}</style></head>
<body><form id="f" method="post" action="${esc(action)}">
<input type="hidden" name="mid" value="${esc(m)}"><input type="hidden" name="orderId" value="${esc(o)}"><input type="hidden" name="txnToken" value="${esc(t)}">
<div><div class="s"></div><div>Opening Paytm secure payment…</div><div style="color:#5b6785;font-size:14px;margin-top:4px">Paytm से सुरक्षित भुगतान खुल रहा है…</div>
<noscript><button type="submit">Continue to Paytm</button></noscript></div></form>
<script>document.getElementById('f').submit()</script></body></html>`;
  return new Response(html, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'referrer-policy': 'no-referrer' } });
}
