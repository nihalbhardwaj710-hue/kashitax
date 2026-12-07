// Paytm sends the customer back here after paying. We never trust what the browser sends:
// we ask our Supabase function, which asks Paytm's own status API, and only then show "Paid".
const FN = 'https://cseihjydtgbkqjfghmew.supabase.co/functions/v1/paytm';

async function orderFrom(request) {
  const u = new URL(request.url);
  let o = u.searchParams.get('o') || '';
  if (!o && request.method === 'POST') {
    try { const f = await request.formData(); o = String(f.get('ORDERID') || f.get('orderId') || ''); } catch {}
  }
  return /^KT[0-9]+_[a-z0-9]+$/.test(o) ? o : '';
}

async function handle({ request }) {
  const o = await orderFrom(request);
  let st = 'unknown', req = '';
  if (o) {
    for (let i = 0; i < 3; i++) {
      try {
        const r = await fetch(FN, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ a: 'check', o }) });
        const j = await r.json(); st = j.status || 'unknown'; req = j.request_id || '';
      } catch { st = 'unknown'; }
      if (st !== 'pending') break;
      await new Promise((r) => setTimeout(r, 2000));
    }
  }
  const kt = o ? o.split('_')[0].replace('KT', 'KT-') : '';
  const ALL = {
    success: ['✅', 'Payment received', 'भुगतान मिल गया', 'Your work will start now. You can go back to the app.', 'अब आपका काम शुरू होगा। ऐप पर वापस जाएँ।', '#0f8a4a'],
    failed: ['❌', 'Payment failed', 'भुगतान नहीं हुआ', 'No money was taken. If money was cut, it comes back to your account automatically.', 'पैसा नहीं कटा। अगर कटा है तो अपने आप वापस आ जाएगा।', '#c62828'],
    pending: ['⏳', 'Payment is being checked', 'भुगतान जाँचा जा रहा है', 'This can take a few minutes. The app will update by itself.', 'इसमें कुछ मिनट लग सकते हैं। ऐप अपने आप अपडेट होगा।', '#b26a00'],
    unknown: ['⏳', 'We could not check the payment yet', 'भुगतान अभी जाँच नहीं पाए', 'Open the app and check your request.', 'ऐप खोलकर अपना अनुरोध देखें।', '#b26a00'],
  };
  const t = ALL[st] || ALL.unknown;
  const app = `kashitax://pay-done?o=${encodeURIComponent(o)}&s=${encodeURIComponent(st)}${req ? '&r=' + encodeURIComponent(req) : ''}`;
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${t[1]}</title><meta name="robots" content="noindex">
<style>body{font:16px system-ui,sans-serif;color:#0b1b3f;display:grid;place-items:center;min-height:90vh;margin:0;padding:0 20px;text-align:center}
.i{font-size:46px}h1{font-size:22px;margin:10px 0 2px;color:${t[5]}}h2{font-size:17px;margin:0 0 12px;font-weight:600;color:${t[5]}}
p{margin:4px 0;color:#3d4a66;font-size:14.5px}.k{color:#5b6785;font-size:13px;margin-top:10px}
a{display:inline-block;margin-top:18px;font:600 15px system-ui;background:#1f5eff;color:#fff;border-radius:10px;padding:12px 22px;text-decoration:none}</style></head>
<body><div><div class="i">${t[0]}</div><h1>${t[1]}</h1><h2>${t[2]}</h2><p>${t[3]}</p><p>${t[4]}</p>
${kt ? `<div class="k">${kt}</div>` : ''}<a href="${app}">Back to Kashi Universe app</a></div>
<script>setTimeout(function(){location.href=${JSON.stringify(app)}},1800)</script></body></html>`;
  return new Response(html, { headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' } });
}
export const onRequestPost = handle;
export const onRequestGet = handle;
