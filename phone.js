/* Phone and tablet: two keys with every picture. Center brings the picture back to the middle; Full screen hides the bars of the site around it.
   The same file serves the histology, embryology and radiology atlases. */
const $ = (s) => document.querySelector(s), seen = (s) => { const e = $(s); return !!e && !e.hidden && !e.closest('[hidden]'); };
const TXT = { c: ['Center', 'Centrer', 'Centrar', 'Centralizar', 'Zentrieren', 'توسيط', '居中', '中央へ', '가운데로', 'बीच में'],
  f: ['Full screen', 'Plein écran', 'Pantalla completa', 'Tela cheia', 'Vollbild', 'ملء الشاشة', '全屏', '全画面', '전체 화면', 'पूरी स्क्रीन'],
  x: ['Exit', 'Quitter', 'Salir', 'Sair', 'Beenden', 'خروج', '退出', '終了', '나가기', 'बाहर'] };
const reset = (s) => $(s).dispatchEvent(new MouseEvent('dblclick', { bubbles: true, cancelable: true }));   // every picture returns to its first place on a double click
const follow = () => { const b = $('#aCam'); b.click(); if (!b.classList.contains('on')) b.click(); };          // an animation returns to its own camera
// name, is it open, where the keys sit, how it is centred
const VIEWS = [
  ['film', () => seen('#fv') && seen('#fvB'), '#fvBar', () => reset('#fvW')],
  ['pair', () => seen('#pv') && seen('#pvB'), '#pvBar', null],
  ['les', () => seen('#lesView'), '#lesStage', () => $('#lesView').classList.contains('is3') ? follow() : reset('#lesCv')],
  ['anim', () => seen('#anim'), '#aBar', follow],
  ['e3d', () => seen('#e3d'), '#e3dTools', () => $('#e3dReset').click()],
  ['img', () => seen('#hViewer'), '#hZoom', () => reset('#hCv')],
  ['rad', () => !!$('#radView') && !seen('#fv'), '#radView', () => reset('#radCv')]
];
const box = document.createElement('span'); box.id = 'mTools';
box.innerHTML = `<button id="mCenter" class="icon"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3.2"/><path d="M12 2.5v4M12 17.5v4M2.5 12h4M17.5 12h4"/></svg><b></b></button>
<button id="mBig" class="icon"><svg viewBox="0 0 24 24"><path class="a" d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/><path class="z" d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg><b></b></button>`;
const touch = matchMedia('(max-width:760px),(max-height:480px) and (orientation:landscape),(hover:none) and (pointer:coarse)');
let cur = null, wait = 0;
const big = () => document.body.classList.contains('mbig');
function words() {
  const i = Math.max(0, ['en', 'fr', 'es', 'pt', 'de', 'ar', 'zh', 'ja', 'ko', 'hi'].indexOf(document.documentElement.lang.slice(0, 2))), set = (q, s) => { const b = $(q); if (b && b.getAttribute('aria-label') !== s) { b.lastChild.textContent = s; b.setAttribute('aria-label', s); } };
  set('#mCenter', TXT.c[i]); set('#mBig', TXT[big() ? 'x' : 'f'][i]);
}
function full(on, native = true) {
  document.body.classList.toggle('mbig', on); words();
  if (native) try { if (on) document.documentElement.requestFullscreen?.().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); } catch { /* not allowed here */ }
  dispatchEvent(new Event('resize')); if (cur && cur[3]) for (const ms of [120, 450]) setTimeout(() => { if (cur && cur[3] && cur[0] !== 'anim') cur[3](); }, ms);
}
function place() {
  wait = 0; const v = touch.matches ? VIEWS.find(x => x[1]()) : null;
  if (v !== cur) {
    cur = v || null; document.body.classList.toggle('mph', !!cur); for (const x of VIEWS) document.body.classList.toggle('mv-' + x[0], x === cur);
    if (cur) { $(cur[2]).append(box); $('#mCenter').hidden = !cur[3]; words(); }
  }
  if (!cur && big()) full(false);
}
const later = () => { wait ||= requestAnimationFrame(place); };
box.addEventListener('pointerdown', (e) => e.stopPropagation()); box.addEventListener('dblclick', (e) => e.stopPropagation());
box.onclick = (e) => { e.stopPropagation(); const b = e.target.closest('button'); if (!b || !cur) return; if (b.id === 'mBig') full(!big()); else if (cur[3]) cur[3](); };
new MutationObserver(later).observe(document.body, { subtree: true, attributes: true, attributeFilter: ['hidden'] }); new MutationObserver(later).observe(document.body, { childList: true });
new MutationObserver(words).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
touch.addEventListener('change', later); addEventListener('orientationchange', later);
document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && big()) full(false, false); });
document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && big()) { e.stopImmediatePropagation(); full(false); } }, true);
later();
