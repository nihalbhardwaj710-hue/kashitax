// TEMPORARY test: can Paytm's order-status check be reached from Cloudflare's India servers?
// Only checks a made-up order number; shows the reply. Will be removed after the test.
export async function onRequest({ request }) {
  const order = 'KTTEST0001';
  const q = encodeURIComponent(JSON.stringify({ MID: 'RnDsUZ10719256225463', ORDERID: order }));
  const out = { server: request.cf && request.cf.colo, country: request.cf && request.cf.country };
  for (const host of ['securegw.paytm.in', 'securegw.paytmpayments.in']) {
    try {
      const r = await fetch('https://' + host + '/merchant-status/getTxnStatus?JsonData=' + q, { headers: { accept: 'application/json' } });
      out[host] = { status: r.status, body: (await r.text()).slice(0, 200) };
    } catch (e) { out[host] = String(e); }
  }
  return new Response(JSON.stringify(out, null, 2), { headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
}
