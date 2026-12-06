// Same-site path to Supabase, so the website works even where a mobile network blocks *.supabase.co.
// Only the REST and Auth APIs are passed through; nothing is stored here.
const UPSTREAM = 'https://cseihjydtgbkqjfghmew.supabase.co';
const ALLOWED = /^\/sb\/(rest\/v1|auth\/v1)\//;
const PASS = ['apikey', 'authorization', 'content-type', 'prefer', 'accept', 'range', 'x-client-info'];

export async function onRequest({ request }) {
  const url = new URL(request.url);
  if (!ALLOWED.test(url.pathname)) return new Response('Not found', { status: 404 });
  if (request.method === 'OPTIONS') return new Response(null, { status: 204 });
  const target = UPSTREAM + url.pathname.replace(/^\/sb/, '') + url.search;
  const headers = new Headers();
  for (const h of PASS) { const v = request.headers.get(h); if (v) headers.set(h, v); }
  const init = { method: request.method, headers };
  if (!['GET', 'HEAD'].includes(request.method)) init.body = await request.arrayBuffer();
  const r = await fetch(target, init);
  const out = new Headers();
  for (const h of ['content-type', 'content-range', 'preference-applied']) { const v = r.headers.get(h); if (v) out.set(h, v); }
  out.set('cache-control', 'no-store');
  return new Response(r.body, { status: r.status, headers: out });
}
