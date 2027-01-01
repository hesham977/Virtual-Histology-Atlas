/* Sign-in, registration and public visit counters (Firebase Auth + Firestore, free Spark plan).
   Loaded after the atlas so it never delays the page. The same file is used by the four atlases: they share one
   address, so one sign-in works in all of them. Each atlas has its own counter document (PAGE). */
import { firebaseConfig } from './firebase-config.js?v=ui58';
import { t } from './i18n.js?v=ui58';
import { appCheck } from './shared/appcheck.js';
const V = '11.0.2', CDN = `https://www.gstatic.com/firebasejs/${V}`;
const PAGE = document.documentElement.dataset.atlas || 'site', KEY = PAGE === 'site' ? 'atlas.visitor' : 'atlas.visitor.' + PAGE;
const $ = (s) => document.querySelector(s);
let A, F, auth, db;

async function boot() {
  const [app, au, fs, check] = await Promise.all([import(`${CDN}/firebase-app.js`), import(`${CDN}/firebase-auth.js`), import(`${CDN}/firebase-firestore.js`), appCheck(CDN)]);
  A = au; F = fs;
  const fb = app.initializeApp(firebaseConfig); check(fb);
  auth = A.getAuth(fb); db = F.getFirestore(fb);
  A.onAuthStateChanged(auth, showUser);
  await countVisit();
}

/* ---------------- counters */
function storeGet(k) { try { return localStorage.getItem(k); } catch { return null; } }
function storeSet(k, v) { try { localStorage.setItem(k, v); } catch { /* storage blocked */ } }
async function countVisit() {
  const ref = F.doc(db, 'stats', PAGE);
  const firstTime = !storeGet(KEY);
  try {
    await F.runTransaction(db, async (tx) => {
      const s = await tx.get(ref);
      if (!s.exists()) tx.set(ref, { views: 1, visitors: 1, ...(PAGE === 'site' ? { users: 0 } : {}) });
      else tx.update(ref, { views: F.increment(1), ...(firstTime ? { visitors: F.increment(1) } : {}) });
    });
    if (firstTime) storeSet(KEY, '1');
  } catch (e) { console.warn('stats', e.message); }
  try { const s = await F.getDoc(ref); if (s.exists()) renderStats(s.data()); } catch { /* offline */ }
}
let last = null;
function renderStats(d) {
  if (d) last = d; if (!last) return; d = last;
  const n = (x) => (x || 0).toLocaleString(document.documentElement.lang || 'en');
  $('#stats').innerHTML = `<span title="${t('st_views')}"><svg viewBox="0 0 24 24"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>${n(d.views)}</span>
    <span title="${t('st_visitors')}"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 4 6"/></svg>${n(d.visitors)}</span>${PAGE === 'site' ? `
    <span title="${t('st_users')}"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>${n(d.users)}</span>` : ''}`;
  $('#stats').hidden = false;
}

/* ---------------- sign-in dialog */
let mode = 'in';
const ONE = { en: 'One free account works in all four atlases. No account? You can still read everything.', fr: 'Un seul compte gratuit pour les quatre atlas. Sans compte, vous pouvez quand même tout consulter.', es: 'Una sola cuenta gratuita para los cuatro atlas. Sin cuenta también puedes verlo todo.', pt: 'Uma única conta gratuita para os quatro atlas. Sem conta, você também pode ver tudo.', de: 'Ein kostenloses Konto gilt für alle vier Atlanten. Auch ohne Konto können Sie alles ansehen.', ar: 'حساب مجاني واحد يكفي للأطالس الأربعة. وبدون حساب يمكنك أيضًا تصفّح كل شيء.', zh: '一个免费账户即可用于全部四个图谱。没有账户，也能浏览所有内容。', ja: '無料アカウントひとつで4つのアトラスすべてが使えます。アカウントがなくても、すべてご覧いただけます。', ko: '무료 계정 하나로 네 가지 아틀라스를 모두 이용할 수 있습니다. 계정이 없어도 모두 볼 수 있어요.', hi: 'एक निःशुल्क खाता चारों एटलस में काम करता है। खाता न हो, तब भी आप सब कुछ देख सकते हैं।', it: 'Un solo account gratuito vale per tutti e quattro gli atlanti. Anche senza account puoi consultare tutto.', tr: 'Tek bir ücretsiz hesap dört atlasta da geçerlidir. Hesabınız olmasa da her şeye bakabilirsiniz.', vi: 'Một tài khoản miễn phí dùng được cho cả bốn atlas. Không có tài khoản, bạn vẫn xem được tất cả.' };
const HEY = { en: 'Welcome', fr: 'Bienvenue', es: 'Te damos la bienvenida', pt: 'Boas-vindas', de: 'Willkommen', ar: 'أهلًا بك', zh: '欢迎', ja: 'ようこそ', ko: '환영합니다', hi: 'आपका स्वागत है', it: 'Ti diamo il benvenuto', tr: 'Hoş geldiniz', vi: 'Chào mừng bạn' };
function openDlg(m = 'in') { mode = m; $('#authDlg').hidden = false; $('#auMsg').textContent = ''; setMode(); setTimeout(() => $('#auEmail').focus(), 50); }
function setMode() {
  const reg = mode === 'up';
  $('#auOne').textContent = ONE[document.documentElement.lang] || ONE.en;
  $('#auTitle').textContent = reg ? t('au_register') : HEY[document.documentElement.lang] || HEY.en;
  $('#auName').hidden = !reg; $('#auGo').textContent = t(reg ? 'au_create' : 'au_signin');
  const pw = $('#auPass'); pw.minLength = reg ? 10 : 6; pw.placeholder = reg ? t('au_pass') : t('au_pass').replace(/\s*[(\uff08].*$/, ''); pw.autocomplete = reg ? 'new-password' : 'current-password';   // new accounts: 10 characters (the rule of Firebase); older ones may be shorter
  $('#auSwitch').textContent = t(reg ? 'au_have' : 'au_new'); $('#auForgot').hidden = reg;
}
function err(e) {
  const c = (e && e.code) || '';
  const k = /invalid-credential|wrong-password|user-not-found/.test(c) ? 'au_bad' : /email-already/.test(c) ? 'au_exists' : /weak-password|password-does-not-meet/.test(c) ? 'au_weak' : /invalid-email/.test(c) ? 'au_bademail' : /popup/.test(c) ? 'au_popup' : 'au_fail';
  $('#auMsg').textContent = t(k); $('#auMsg').className = 'bad';
}
async function afterSignUp(user) {
  try {
    await F.setDoc(F.doc(db, 'users', user.uid), { name: user.displayName || '', created: F.serverTimestamp(), lang: document.documentElement.lang }, { merge: true });
    await F.updateDoc(F.doc(db, 'stats', 'site'), { users: F.increment(1), views: F.increment(1) });
  } catch (e) { console.warn('profile', e.message); }
}
function wire() {
  $('#signBtn').onclick = () => (auth && auth.currentUser ? $('#userMenu').hidden = !$('#userMenu').hidden : openDlg('in'));
  $('#auClose').onclick = () => ($('#authDlg').hidden = true);
  $('#authDlg').onclick = (e) => { if (e.target.id === 'authDlg') $('#authDlg').hidden = true; };
  $('#auSwitch').onclick = () => { mode = mode === 'in' ? 'up' : 'in'; setMode(); };
  $('#auGoogle').onclick = async () => {
    if (!auth) return err();
    try { const r = await A.signInWithPopup(auth, new A.GoogleAuthProvider()); if (A.getAdditionalUserInfo(r)?.isNewUser) await afterSignUp(r.user); $('#authDlg').hidden = true; } catch (e) { err(e); }
  };
  $('#auForm').onsubmit = async (e) => {
    e.preventDefault(); if (!auth) return err();
    const em = $('#auEmail').value.trim(), pw = $('#auPass').value;
    try {
      if (mode === 'up') { const r = await A.createUserWithEmailAndPassword(auth, em, pw); const nm = $('#auName').value.trim(); if (nm) await A.updateProfile(r.user, { displayName: nm }); await A.sendEmailVerification(r.user).catch(() => {}); await afterSignUp(r.user); }
      else await A.signInWithEmailAndPassword(auth, em, pw);
      $('#authDlg').hidden = true; $('#auPass').value = '';
    } catch (e2) { err(e2); }
  };
  $('#auForgot').onclick = async () => {
    const em = $('#auEmail').value.trim(); if (!em) { $('#auMsg').textContent = t('au_need_email'); $('#auMsg').className = ''; return; }
    if (!auth) return err();
    try { await A.sendPasswordResetEmail(auth, em); $('#auMsg').textContent = t('au_reset_sent'); $('#auMsg').className = 'ok'; } catch (e) { err(e); }
  };
  $('#signOut').onclick = async () => { $('#userMenu').hidden = true; await A.signOut(auth); };
  addEventListener('keydown', (e) => { if (e.key !== 'Escape') return; if (!$('#authDlg').hidden) { $('#authDlg').hidden = true; $('#signBtn').focus(); } $('#userMenu').hidden = true; });
  addEventListener('click', (e) => { if (!e.target.closest('.acct')) $('#userMenu').hidden = true; });
}
function showUser(u) {
  const b = $('#signBtn');
  if (u) { const nm = u.displayName || u.email || ''; b.classList.add('in'); b.innerHTML = `<span class="av">${(nm[0] || '?').toUpperCase()}</span>`; b.title = nm; b.setAttribute('aria-label', nm); $('#umName').textContent = nm; $('#umMail').textContent = u.email || ''; }
  else { b.classList.remove('in'); b.innerHTML = `<span data-i18n="au_signin">${t('au_signin')}</span>`; b.title = ''; b.removeAttribute('aria-label'); }
}
new MutationObserver(() => { setMode(); renderStats(); if (auth) showUser(auth.currentUser); }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
// The desktop (offline) app has no account features: hide them and do nothing.
if (location.protocol === 'app:') { const b = $('.acct'); if (b) b.hidden = true; const o = $('#offBtn'); if (o) o.hidden = true; }
else if (location.protocol.startsWith('http')) { wire(); setMode(); boot().catch((e) => console.warn('account', e.message)); }
