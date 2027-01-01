/* Use without internet. The network always comes first, so a new version of the atlas shows at once; the saved copy is used only
   when there is no connection. Sound and film (range requests) are not saved. (c) Prof. Hesham N. Mustafa */
const ROOT = new URL(self.registration.scope).pathname, NAME = ROOT.replace(/\W+/g, '');
const TEXT = `${NAME}-text-1`, MEDIA = `${NAME}-media-1`, MAX = 600;                 // at most 600 pictures and models, the oldest go first
const isMedia = (p) => /\.(webp|png|jpe?g|gz|bin|glb)$/.test(p);
const ours = (u) => u.origin === location.origin && (u.pathname.startsWith(ROOT) || u.pathname.startsWith(ROOT.replace(/\/$/, '-2/')));
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith(NAME + '-') && k !== TEXT && k !== MEDIA) await caches.delete(k);   // only the old copies of this atlas
  await self.clients.claim();
})()));
async function save(req, res) {
  const m = isMedia(new URL(req.url).pathname), c = await caches.open(m ? MEDIA : TEXT);
  await c.put(req, res);
  if (m) { const k = await c.keys(); for (const old of k.slice(0, Math.max(0, k.length - MAX))) await c.delete(old); }
}
async function saved(req) {
  const go = req.mode === 'navigate';
  for (const n of [TEXT, MEDIA]) { const r = await (await caches.open(n)).match(req, { ignoreSearch: go, ignoreVary: true }); if (r) return r; }
  return go ? (await caches.open(TEXT)).match(ROOT, { ignoreVary: true }) : undefined;
}
self.addEventListener('fetch', (e) => {
  const q = e.request; if (q.method !== 'GET' || q.headers.has('range') || !ours(new URL(q.url))) return;
  e.respondWith((async () => {
    let r; try { r = await fetch(q); } catch (err) { const s = await saved(q); if (s) return s; throw err; }
    if (r.status === 200 && r.type === 'basic') e.waitUntil(save(q, r.clone()).catch(() => { /* storage full */ }));
    return r;
  })());
});
self.addEventListener('message', (e) => {
  if (!Array.isArray(e.data?.keep)) return;
  e.waitUntil((async () => {
    for (const u of e.data.keep) {
      const url = new URL(u, location.href); if (!ours(url) || /\.(mp3|mp4)$/.test(url.pathname)) continue;
      const q = new Request(url.href); if (await (await caches.open(isMedia(url.pathname) ? MEDIA : TEXT)).match(q)) continue;
      try { const r = await fetch(q); if (r.status === 200) await save(q, r); } catch { /* next time */ }
    }
  })());
});
