/* Public visit counters for this atlas (Firebase Firestore, free Spark plan).
   Loaded after the atlas so it never delays the page. Same project as the 3D Anatomy Atlas, own counter document. */
import { firebaseConfig } from './firebase-config.js?v=ui49';
import { t } from './i18n.js?v=ui49';
const V = '11.0.2', CDN = `https://www.gstatic.com/firebasejs/${V}`;
const PAGE = 'histology', KEY = 'atlas.visitor.' + PAGE;
const $ = (s) => document.querySelector(s);
function storeGet(k) { try { return localStorage.getItem(k); } catch { return null; } }
function storeSet(k, v) { try { localStorage.setItem(k, v); } catch { /* storage blocked */ } }
let last = null;
function render(d) {
  if (d) last = d; if (!last) return;
  const n = (x) => (x || 0).toLocaleString(document.documentElement.lang || 'en');
  const el = $('#stats');
  el.innerHTML = `<span title="${t('st_views')}"><svg viewBox="0 0 24 24"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>${n(last.views)}</span>
    <span title="${t('st_visitors')}"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 4 6"/></svg>${n(last.visitors)}</span>`;
  el.hidden = false;
}
// App Check is initialized before Firebase services; enforcement is not enabled here.
async function setupAppCheck(fb) {
  try {
    const { initializeAppCheck, ReCaptchaEnterpriseProvider } = await import(`${CDN}/firebase-app-check.js`);
    initializeAppCheck(fb, {
      provider: new ReCaptchaEnterpriseProvider('6LdXdVEuAAAAAADlDiCP3gQQD7WsZhkt9vnAIm2a'),
      isTokenAutoRefreshEnabled: true
    });
  } catch {
    // Keep the atlas available if the attestation library cannot load.
    console.warn('App Check initialization unavailable.');
  }
}

async function boot() {
  const [app, F] = await Promise.all([import(`${CDN}/firebase-app.js`), import(`${CDN}/firebase-firestore.js`)]);
  const fb = app.initializeApp(firebaseConfig);
  await setupAppCheck(fb);
  const db = F.getFirestore(fb);
  const ref = F.doc(db, 'stats', PAGE);
  const firstTime = !storeGet(KEY);
  try {
    await F.runTransaction(db, async (tx) => {
      const s = await tx.get(ref);
      if (!s.exists()) tx.set(ref, { views: 1, visitors: 1 });
      else tx.update(ref, { views: F.increment(1), ...(firstTime ? { visitors: F.increment(1) } : {}) });
    });
    if (firstTime) storeSet(KEY, '1');
  } catch (e) { console.warn('stats', e.message); }
  try { const s = await F.getDoc(ref); if (s.exists()) render(s.data()); } catch { /* offline */ }
}
// Re-label the counters when the language changes.
new MutationObserver(() => render()).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
if (location.protocol.startsWith('http')) boot().catch((e) => console.warn('stats', e.message));
