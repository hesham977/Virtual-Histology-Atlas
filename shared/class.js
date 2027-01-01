/* A class of a teacher, the same file in the four atlases. (c) Prof. Hesham N. Mustafa
   A student joins with the link of the teacher (?class=CODE), signed in and after agreeing. From then on only the name and the number of
   answers and right answers for each topic are sent. Nothing is loaded or shown for anybody else. Rules: firestore.rules of Anatomy-Atlas. */
import { PAGE } from './review.js';
const CDN = 'https://www.gstatic.com/firebasejs/11.0.2', KEY = 'atlas.class', PEND = 'atlas.class.pend.' + PAGE;
const get = (k) => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } };
const put = (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage blocked */ } };
const L = (e, a) => (document.documentElement.lang === 'ar' ? a : e);
const code = (/^[A-Za-z0-9]{12}$/.exec(new URLSearchParams(location.search).get('class') || '') || [])[0];
let A, F, auth, db, timer = 0, busy = false;

async function connect() {      // the connection that account.js has opened
  const [app, au, fs] = await Promise.all(['app', 'auth', 'firestore'].map((m) => import(`${CDN}/firebase-${m}.js`)));
  for (let i = 0; i < 60 && !app.getApps().length; i++) await new Promise((r) => setTimeout(r, 250));
  if (!app.getApps().length) throw new Error('no connection');
  A = au; F = fs; auth = A.getAuth(); db = F.getFirestore(); await auth.authStateReady();
}
const me = () => { const c = get(KEY); return c && auth?.currentUser?.uid === c.uid ? c : null; };
const mine = (c) => F.doc(db, 'classes', c.code, 'members', c.uid);

/* answers are collected and sent together, to keep within the free plan */
function count({ set, ok }) {
  const c = me(); if (!c) return;
  const p = get(PEND), q = p?.uid === c.uid && p.code === c.code ? p : { uid: c.uid, code: c.code, s: {} }, s = q.s[set] ||= [0, 0];
  s[0]++; if (ok) s[1]++; put(PEND, q); clearTimeout(timer); timer = setTimeout(send, 20000);
}
async function send() {
  const c = me(), p = get(PEND); if (busy || !c || !p || p.uid !== c.uid || p.code !== c.code) return;
  busy = true; put(PEND, null);
  const inc = F.increment, s = {}; let n = 0, r = 0;
  for (const [k, [a, b]] of Object.entries(p.s)) { s[k] = { n: inc(a), r: inc(b) }; n += a; r += b; }
  try { await F.setDoc(mine(c), { updated: F.serverTimestamp(), [PAGE]: { n: inc(n), r: inc(r), s } }, { merge: true }); } catch (e) {
    const now = get(PEND) || { uid: c.uid, code: c.code, s: {} };                        // keep them for the next time
    for (const [k, [a, b]] of Object.entries(p.s)) { const z = now.s[k] ||= [0, 0]; z[0] += a; z[1] += b; }
    put(PEND, now); console.warn('class', e.message);
    if (e.code === 'permission-denied') { try { if (!(await F.getDoc(mine(c))).exists()) { put(KEY, null); put(PEND, null); menu(); } } catch { /* later */ } }   // the class was deleted
  } finally { busy = false; }
}

/* the line in the account menu: name of the class and the way out */
function menu() {
  document.getElementById('umClass')?.remove(); const c = me(), m = document.getElementById('userMenu'); if (!c || !m) return;
  const b = document.createElement('button'); b.id = 'umClass'; b.textContent = L(`Leave the class: ${c.name}`, `مغادرة الصف: ${c.name}`);
  b.onclick = async () => {
    if (!confirm(L('Leave this class? Your results are deleted from it.', 'هل تريد مغادرة الصف؟ ستُحذف نتائجك منه.'))) return;
    try { await F.deleteDoc(mine(c)); put(KEY, null); put(PEND, null); menu(); } catch { alert(L('This did not work. Try again with a connection.', 'لم تنجح العملية. حاول مرة أخرى مع اتصال بالإنترنت.')); }
  };
  m.insertBefore(b, document.getElementById('signOut'));
}

/* the question to the student */
function dialog() {
  const d = document.createElement('dialog'); d.dir = L('ltr', 'rtl');
  d.style.cssText = 'max-width:430px;width:calc(100% - 32px);border:0;border-radius:16px;padding:22px;background:#1d2027;color:#f2f2f2;font:16px/1.6 system-ui,Arial,sans-serif';
  const line = (tag, s) => { const e = document.createElement(tag); e.textContent = s; d.appendChild(e); return e; };
  const btn = (s, gold) => { const b = line('button', s); b.type = 'button'; b.style.cssText = `margin:8px 0;margin-inline-end:8px;padding:10px 18px;border:0;border-radius:10px;font:600 15px system-ui,Arial,sans-serif;cursor:pointer;background:${gold ? '#e7c98f' : '#3a3f4a'};color:${gold ? '#111' : '#fff'}`; return b; };
  const close = () => { d.close(); d.remove(); const u = new URL(location.href); u.searchParams.delete('class'); history.replaceState(null, '', u); };
  d.oncancel = (e) => { e.preventDefault(); close(); };
  document.body.appendChild(d); return { d, line, btn, close };
}
async function join() {
  const u = auth.currentUser, w = dialog();
  if (!u) {
    w.line('h3', L('Join a class', 'الانضمام إلى صف')).style.marginTop = 0; w.line('p', L('Sign in first. One free account works in the four atlases.', 'سجّل الدخول أولًا. حساب مجاني واحد يكفي للأطالس الأربعة.'));
    w.btn(L('Sign in', 'تسجيل الدخول'), true).onclick = () => { w.d.close(); w.d.remove(); document.getElementById('signBtn').click(); const off = A.onAuthStateChanged(auth, (x) => { if (x) { off(); join(); } }); };
    w.btn(L('Not now', 'ليس الآن')).onclick = w.close; w.d.showModal(); return;
  }
  let c = null, off = false;
  for (let i = 0; i < 4; i++) {      // a slow connection is not a missing class: try again before saying anything
    try { const s = await F.getDoc(F.doc(db, 'classes', code)); off = false; c = s.exists() ? s.data() : null; break; } catch (e) { off = true; console.warn('class', e.message); await new Promise((r) => setTimeout(r, 2500)); }
  }
  if (off) {
    w.line('p', L('The connection is slow or missing. Check the internet and try again.', 'الاتصال بطيء أو مقطوع. تحقق من الإنترنت ثم حاول مرة أخرى.'));
    w.btn(L('Try again', 'حاول مرة أخرى'), true).onclick = () => { w.d.close(); w.d.remove(); join(); }; w.btn(L('Not now', 'ليس الآن')).onclick = w.close; w.d.showModal(); return;
  }
  if (!c) { w.line('p', L('This class was not found. Ask your teacher for a new link.', 'لم يُعثر على هذا الصف. اطلب من أستاذك رابطًا جديدًا.')); w.btn(L('Close', 'إغلاق'), true).onclick = w.close; w.d.showModal(); return; }
  w.line('h3', L(`Join the class: ${c.name}`, `الانضمام إلى الصف: ${c.name}`)).style.marginTop = 0;
  w.line('p', L('Your teacher will see your name, the number of your answers and right answers for each topic in the four atlases, and the date of the last answer. Your e-mail and the single answers are not shared. You can leave at any time from the account menu, and your results are then deleted.', 'سيرى أستاذك اسمك، وعدد إجاباتك والصحيح منها في كل موضوع في الأطالس الأربعة، وتاريخ آخر إجابة. لا يُشارَك بريدك ولا إجاباتك المفردة. يمكنك المغادرة في أي وقت من قائمة الحساب، وعندها تُحذف نتائجك.'));
  const nm = document.createElement('input'); nm.value = u.displayName || ''; nm.maxLength = 120; nm.placeholder = L('Your name', 'اسمك'); nm.setAttribute('aria-label', nm.placeholder);
  nm.style.cssText = 'display:block;width:100%;box-sizing:border-box;padding:10px;border-radius:10px;border:1px solid #5a606c;background:#111317;color:#fff;font:16px system-ui,Arial,sans-serif'; w.d.appendChild(nm);
  const msg = w.line('p', ''); msg.setAttribute('role', 'status');
  const go = w.btn(L('I agree, join', 'أوافق، انضمام'), true); w.btn(L('Not now', 'ليس الآن')).onclick = w.close;
  go.onclick = async () => {
    const name = nm.value.trim(); if (!name) { msg.textContent = L('Write your name.', 'اكتب اسمك.'); nm.focus(); return; }
    go.disabled = true;
    try { const x = { code, name: c.name, uid: u.uid }; await F.setDoc(mine(x), { name, updated: F.serverTimestamp() }, { merge: true }); put(KEY, x); put(PEND, null); menu(); w.close(); }
    catch (e) { console.warn('class', e.message); go.disabled = false; msg.textContent = L('This did not work. Try again.', 'لم تنجح العملية. حاول مرة أخرى.'); }
  };
  w.d.showModal();
}

if ((code || get(KEY)) && /^https?:$/.test(location.protocol)) connect().then(() => {
  addEventListener('atlas:graded', (e) => count(e.detail));
  document.addEventListener('visibilitychange', () => { if (document.hidden) send(); });
  A.onAuthStateChanged(auth, () => { menu(); send(); });
  new MutationObserver(menu).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  if (code && me()?.code !== code) join();
}).catch((e) => console.warn('class', e.message));
