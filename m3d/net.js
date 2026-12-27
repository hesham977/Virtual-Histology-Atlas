/* Downloads that survive a weak connection: a few files at a time, repeated when they fail, and the 3D model files kept in the browser
   so that the next visit opens without downloading them again. */
const NAME = 'atlas-models', MAX = 4, TRIES = 5, STALL = 25000;
let busy = 0; const line = [], wait = (ms) => new Promise((f) => setTimeout(f, ms));
const slot = () => busy < MAX ? (busy++, Promise.resolve()) : new Promise((f) => line.push(f));
const free = () => { const f = line.shift(); if (f) f(); else busy--; };
const store = async () => { try { return await caches.open(NAME); } catch { return null; } };   // not available in private windows of some browsers
const online = () => navigator.onLine !== false ? Promise.resolve() : new Promise((f) => { const g = () => { removeEventListener('online', g); f(); }; addEventListener('online', g); setTimeout(g, 20000); });

async function once(url, onBytes, fresh) {
  const ac = new AbortController(); let tm = setTimeout(() => ac.abort(), STALL), got = 0;
  try {
    const r = await fetch(url, { signal: ac.signal, ...(fresh ? { cache: 'reload' } : {}) });
    if (!r.ok) { const e = new Error(`${url.split('?')[0]}: HTTP ${r.status}`); e.gone = r.status === 404; throw e; }
    if (!r.body) return new Uint8Array(await r.arrayBuffer());
    const rd = r.body.getReader(), parts = [];
    for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); got += value.length; onBytes?.(value.length); clearTimeout(tm); tm = setTimeout(() => ac.abort(), STALL); }
    const all = new Uint8Array(got); let o = 0; for (const p of parts) { all.set(p, o); o += p.length; } return all;
  } catch (e) { onBytes?.(-got); throw e; } finally { clearTimeout(tm); }
}
// keep: store the file in the browser (its address carries a fingerprint of the content, so a stored copy never goes stale)
export async function bytes(url, { keep = false, onBytes, fresh = false } = {}) {
  const c = keep ? await store() : null;
  if (c && !fresh) { try { const h = await c.match(url); if (h) { const b = new Uint8Array(await h.arrayBuffer()); onBytes?.(b.length); return b; } } catch { /* read it from the network */ } }
  await slot();
  try {
    for (let k = 0; ; k++) {
      try {
        const b = await once(url, onBytes, fresh || k > 1);
        if (c) (async () => { try { await c.delete(url, { ignoreSearch: true }); await c.put(url, new Response(b)); } catch { /* storage full */ } })();
        return b;
      } catch (e) { if (e.gone || k >= TRIES - 1) { e.net = !e.gone; throw e; } await wait(600 * 2 ** k); await online(); }
    }
  } finally { free(); }
}
export const json = async (url, o) => JSON.parse(new TextDecoder().decode(await bytes(url, o)));
export const isNet = (e) => !!e && (e.net || /failed to fetch|networkerror|load failed|dynamically imported|importing a module/i.test(e.message || ''));
