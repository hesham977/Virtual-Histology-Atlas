// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* A small stage of its own for skin maps and enlarged models: one scene, a list of parts, names on both sides, "test me" and "find it".
   A model is { title, note, parts: [{ id, n, c, d, at:[x,y,z] | [[x,y,z],…] }], root: THREE.Object3D, hit(face, object) -> part id, paint(part ids lit, ids hidden), views, credit } */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { t, dn, tx } from './words-of.js?v=ui58';
import * as nm from './names.js?v=ui58';

const NS = 'http://www.w3.org/2000/svg', ICON = { x: 'M6 6l12 12M18 6 6 18', eye: 'M2 12s4-6.500 10-6.500S22 12 22 12s-4 6.500-10 6.500S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z', all: 'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5' };
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const k in a) if (k === 'cls') e.className = a[k]; else if (k.startsWith('on')) e[k] = a[k]; else e.setAttribute(k, a[k]); e.append(...kids); return e; };
const svg = (d) => { const s = document.createElementNS(NS, 'svg'), p = document.createElementNS(NS, 'path'); s.setAttribute('viewBox', '0 0 24 24'); p.setAttribute('d', d); s.append(p); return s; };
let C, el = null, U = {}, R, scene, cam, ctl, cv, ov, g, M = null, menu = null, cur = '', open = false, raf = 0, dirty = true, hot = null, pick = null, names = false, test = false, quiz = null, seen = new Set(), off = new Set(), job = 0, hits = [], fly = null, turned = null;
const ray = new THREE.Raycaster(), P = (id) => M.byId.get(id), full = (p) => dn(p.n) + (p.x || ''), nameOf = (id) => full(P(id)), v3 = new THREE.Vector3(), v4 = new THREE.Vector3();
export const isOpen = () => open;
export function init(api) { C = api; }
export function langChanged() { if (!el) return; const was = open && menu; el.remove(); el = null; R?.dispose(); if (was) show(menu, cur); }

/* menu: { key, title, items: [{ id, label, load: () => Promise<model>, hash }], tabs: [{ id, group, label, pick: (current id) => id, on: (current id) => bool }] }; without tabs every item is a tab */
const tabs = () => menu.tabs || menu.items;
export async function show(m, id) {
  menu = m; open = true; names = nm.all(); document.body.classList.add('sec'); if (!el || el.dataset.menu !== m.key) { if (el) { el.remove(); R.dispose(); } build(); } el.hidden = false; cancelAnimationFrame(raf); loop();
  await use(m.items.some((i) => i.id === id) ? id : m.items[0].id);
}
// opened from another atlas on one word: the part is shown and its card is open
export function pickPart(k) { if (M?.byId?.has(k)) { pick = null; choose(k, true); } }
export function close() { open = false; quiz = null; cancelAnimationFrame(raf); raf = 0; document.body.classList.remove('sec'); if (el) el.hidden = true; if (/^#(skin|model|xray|attach)=/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); }

function build() {
  U = { segs: [] }; cv = h('canvas', { tabindex: 0, 'aria-label': menu.title() }); ov = h('canvas', { cls: 'st3o', 'aria-hidden': 'true' }); g = ov.getContext('2d');
  const btn = (x, on) => h('button', { type: 'button', onclick: on }, x);
  U.menu = h('div', {}); if (tabs().length > 5) U.menu.append(h('select', { cls: 'st3s', 'aria-label': menu.title(), onchange: (e) => use(e.target.value) }, ...tabs().map((i) => h('option', { value: i.id }, i.label())))); else for (const grp of new Set(tabs().map((i) => i.group || ''))) { const box = h('div', { cls: 'sseg', role: 'group' }); for (const i of tabs().filter((q) => (q.group || '') === grp)) box.append(h('button', { type: 'button', 'data-v': i.id, onclick: () => use(i.pick ? i.pick(cur) : i.id) }, i.label())); U.menu.append(box); }
  U.menu.className = 'st3m'; U.views = h('div', { cls: 'sseg', role: 'group' }); U.bN = btn(t('sec_names'), () => { names = !names || test; test = false; nm.set(names ? 'all' : 'hover'); sync(); }); U.bT = btn(t('sec_test'), () => { test = !test; seen.clear(); quiz = null; U.ask.hidden = true; sync(); }); U.bQ = btn(t('sec_quiz'), () => quiz ? stopQuiz() : startQuiz());
  U.tip = h('div', { cls: 'stip', hidden: '' }); U.card = h('div', { cls: 'scard st3c', hidden: '' }); U.ask = h('div', { cls: 'sask', hidden: '' }); U.wait = h('i', { cls: 'swait', hidden: '' }); U.list = h('ul', { cls: 'st3l' }); U.note = h('p', { cls: 'st3n' }); U.stage = h('div', { cls: 'sstage' }, cv, ov, U.tip, U.card, U.ask, U.wait); U.foot = h('footer', { dir: 'ltr' });
  el = h('section', { id: 'stView', cls: 'st3', hidden: '', 'data-menu': menu.key }, h('header', {}, h('h2', {}, menu.title()), U.menu, U.views, h('span', { cls: 'sgap' }), U.bN, U.bT, U.bQ, h('button', { type: 'button', cls: 'icon tiny', title: t('close'), 'aria-label': t('close'), onclick: close }, svg(ICON.x))),
    h('div', { cls: 'sbody' }, U.stage, h('aside', { cls: 'st3a' }, U.note, U.list)), U.foot);
  document.body.append(el);
  R = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' }); R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = .92; R.localClippingEnabled = true;
  scene = new THREE.Scene(); scene.background = new THREE.Color('#0b0d11'); const pm = new THREE.PMREMGenerator(R); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .38;
  cam = new THREE.PerspectiveCamera(32, 1, .02, 400); const key = new THREE.DirectionalLight('#fff3e2', 1.9), fill = new THREE.DirectionalLight('#cfe0ff', .45); key.position.set(-1.2, 1.6, 2); fill.position.set(2, .3, .6); cam.add(key, fill, key.target, fill.target); key.target.position.set(0, 0, -2); fill.target.position.set(0, 0, -2); scene.add(cam);
  ctl = new OrbitControls(cam, cv); ctl.enableDamping = true; ctl.dampingFactor = .09; ctl.addEventListener('change', () => { dirty = true; rest = performance.now(); }); events();
}
async function use(id) {
  const it = menu.items.find((i) => i.id === id), my = ++job; const late = setTimeout(() => { if (my === job) U.wait.hidden = false; }, 150);
  try {
    const m = await it.load(); if (my !== job || !open) return; const keep = M && M.kin && M.kin === m.kin; if (M) scene.remove(M.root); M = m; cur = id; M.byId = new Map(M.parts.map((p) => [p.id, p])); scene.add(M.root); seenAt.x = 1e9; ctl.enableRotate = !M.flat; ctl.zoomToCursor = !!M.flat; ctl.screenSpacePanning = true; ctl.mouseButtons.LEFT = M.flat ? THREE.MOUSE.PAN : THREE.MOUSE.ROTATE; ctl.touches.ONE = M.flat ? THREE.TOUCH.PAN : THREE.TOUCH.ROTATE; blocked = new Set(); rest = performance.now(); off = new Set(M.start || []); hot = pick = null; seen.clear(); quiz = null; U.ask.hidden = true;
    U.note.textContent = tx(M.note || ''); U.foot.textContent = M.credit || ''; U.views.replaceChildren(...Object.keys(M.views).map((k) => h('button', { type: 'button', 'data-v': k, onclick: () => go(M.views[k]) }, t(k)))); U.views.hidden = !!M.flat; if (!keep) go(Object.values(M.views)[0], true); U.stage.querySelector('.st3t')?.remove(); ctl.autoRotate = false; turned = null; el.dataset.model = menu.key; if (M.attach) U.stage.append(M.attach({ go, off: () => off, turn: (v) => { ctl.autoRotate = v; ctl.autoRotateSpeed = 1.6; dirty = true; }, turning: () => ctl.autoRotate, onTurn: (f) => { turned = f; }, picture, sync: () => { if (M === m) { paintList(); light(); } } })); list(); card(); sync(); if (it.hash) history.replaceState(null, '', '#' + it.hash);
  } catch (e) { if (my === job) C.error(e); } finally { clearTimeout(late); if (my === job) U.wait.hidden = true; }
}
// a view is [azimuth, height, distance, target]
function go(v, now) { const [az, up, d, tx = 0, ty = 0, tz = 0] = v, a = az * Math.PI / 180, b = up * Math.PI / 180, asp = cv.clientHeight ? cv.clientWidth / cv.clientHeight : cam.aspect || 1.4, k = M?.flat ? Math.max(d, 1.05 * M.flat / asp / 2 / Math.tan(cam.fov * Math.PI / 360)) : d * Math.max(1, 1.12 / asp), T = new THREE.Vector3(tx, ty, tz), Q = new THREE.Vector3(Math.sin(a) * Math.cos(b), Math.sin(b), Math.cos(a) * Math.cos(b)).multiplyScalar(k).add(T); ctl.minDistance = d * .12; ctl.maxDistance = Math.max(k * 1.2, d * 2.6); if (now) { cam.position.copy(Q); ctl.target.copy(T); ctl.update(); fly = null; } else fly = { p0: cam.position.clone(), t0: ctl.target.clone(), p1: Q, t1: T, s: performance.now() }; dirty = true; }
function sync() {
  const sl = U.menu.querySelector('select'); if (sl) sl.value = cur;
  for (const b of U.menu.querySelectorAll('button')) { const i = tabs().find((q) => q.id === b.dataset.v); b.classList.toggle('on', i.on ? i.on(cur) : i.id === cur); }
  U.bN.classList.toggle('on', names && !test); U.bT.classList.toggle('on', test); U.bQ.classList.toggle('on', !!quiz); el.classList.toggle('hush', !!quiz || test); paintList(); light();
}
function light() { M.paint(new Set([pick, quiz ? null : hot].filter(Boolean)), off); dirty = true; }
function list() {
  U.list.replaceChildren(...M.parts.map((p) => h('li', { 'data-id': p.id }, h('button', { type: 'button', cls: 'st3p', 'aria-label': full(p), onclick: () => choose(p.id, true), onmouseenter: () => { if (!quiz) { hot = p.id; light(); } }, onmouseleave: () => { hot = null; light(); } }, h('i', { style: `background:${p.c}` }), h('span', {}, full(p))),
    h('button', { type: 'button', cls: 'icon tiny', title: t('st_hide'), 'aria-label': t('st_hide'), onclick: () => { off.has(p.id) ? off.delete(p.id) : off.add(p.id); paintList(); light(); } }, svg(ICON.eye)))));
}
function paintList() { for (const li of U.list.children) { li.classList.toggle('on', li.dataset.id === pick); li.classList.toggle('off', off.has(li.dataset.id)); } }
function choose(id, turn) { if (quiz) return; pick = id && id !== pick ? id : turn ? id : null; if (pick) off.delete(pick); card(); paintList(); light(); if (turn && pick) { const a = best(P(pick), true); if (a && a.n) { const T = ctl.target, d = cam.position.distanceTo(T), y = cam.position.y - T.y, q = Math.atan2(a.n[0], a.n[2]); fly = { p0: cam.position.clone(), t0: T.clone(), p1: new THREE.Vector3(Math.sin(q) * Math.sqrt(Math.max(.01, d * d - y * y)), y, Math.cos(q) * Math.sqrt(Math.max(.01, d * d - y * y))).add(T), t1: T.clone(), s: performance.now() }; } } const li = [...U.list.children].find((q) => q.dataset.id === pick); li?.scrollIntoView({ block: 'nearest' }); }
function card() { const c = U.card; c.hidden = !pick || !!quiz || test; if (c.hidden) return; const p = P(pick); c.replaceChildren(h('b', { dir: 'auto' }, dn(p.n)), ...(p.s ? [h('em', { dir: 'auto' }, tx(p.s))] : []), ...[].concat(p.d || []).map((x) => h('span', { dir: 'auto' }, tx(x))), ...(p.rows ? [h('dl', {}, ...p.rows.flatMap(([a, x, c]) => [h('dt', c ? { style: `color:${c}` } : {}, a), h('dd', { dir: 'auto' }, tx(x))]))] : []), ...(p.f ? [h('button', { type: 'button', cls: 'gold', onclick: () => { close(); C.showIn(p.f.sex || C.sex(), p.f.n); } }, t('sec_3d'))] : [])); }

/* ------------------------------------------------------------------ names */
// a name whose point is behind another part of the body is left out: checked with a ray once the camera rests
let rest = 0, last = 0, blocked = new Set(); const seenAt = new THREE.Vector3(1e9, 0, 0);
function occl() { const b = new Set(); for (const p of M.parts) { const a = best(p); if (!a) continue; v4.copy(a.p).sub(cam.position); const d = v4.length(); ray.set(cam.position, v4.normalize()); ray.far = d - (M.eps || .012); if (ray.intersectObject(M.occ || M.root, false).length) b.add(p.id); } ray.far = Infinity; blocked = b; }
const anchors = (p) => (p._a ||= (typeof p.at[0] === 'number' ? [p.at] : p.at).map((a) => ({ p: new THREE.Vector3(a[0], a[1], a[2]), n: a.length > 3 ? [a[3], a[4], a[5]] : null })));
function best(p, any) { let b = null, bs = -9; for (const a of anchors(p)) { let s = 0; if (a.n) { v3.copy(cam.position).sub(a.p).normalize(); s = v3.x * a.n[0] + v3.y * a.n[1] + v3.z * a.n[2]; if (s < .12 && !any) continue; } if (s > bs) { bs = s; b = a; } } return b; }
function tags(W, H) {
  hits = []; g.clearRect(0, 0, W, H); if (quiz) return; const A = [[], []], bare = !names && !test, small = W < 700, fs = small ? 10.5 : 13; g.font = `600 ${fs}px system-ui,"Segoe UI","Noto Sans Arabic",sans-serif`; g.textBaseline = 'middle'; g.direction = document.documentElement.dir || 'ltr';
  for (const p of M.parts) { if (off.has(p.id) || blocked.has(p.id)) continue; const a = best(p); if (!a) continue; v4.copy(a.p).applyMatrix4(M.root.matrixWorld).project(cam); if (v4.z > 1) continue; const x = (v4.x + 1) / 2 * W, y = (1 - v4.y) / 2 * H; if (x < 0 || y < 0 || x > W || y > H) continue; A[x < W / 2 ? 0 : 1].push({ id: p.id, x, y, c: p.c }); }
  if (bare) { for (const z of [...A[0], ...A[1]]) { const on = z.id === hot || z.id === pick; g.fillStyle = on ? '#ffe9a8' : '#fff'; g.strokeStyle = '#000'; g.lineWidth = 1.300; g.beginPath(); g.arc(z.x, z.y, on ? 5 : 3.300, 0, 7); g.fill(); g.stroke(); hits.push({ id: z.id, dot: 1, x0: z.x - 9, x1: z.x + 9, y0: z.y - 9, y1: z.y + 9, d: z }); } return; }   // names hidden: a point on every part, its name under the pointer
  const gap = Math.abs(A[0].length - A[1].length); if (gap > 6) { const [f, to] = A[0].length > A[1].length ? [A[0], A[1]] : [A[1], A[0]]; f.sort((a, b) => Math.abs(a.x - W / 2) - Math.abs(b.x - W / 2)); to.push(...f.splice(0, gap >> 1)); }
  A.forEach((q, r) => {
    const lh = fs + (small ? 4 : 7), room = Math.floor((H - 30) / lh); q.sort((a, b) => a.y - b.y); while (q.length > room) q.splice(1 + Math.floor(q.length / 2), 1);
    let y = 18; for (const z of q) { z.t = Math.max(y, z.y); y = z.t + lh; } let lim = H - 16; for (const z of [...q].reverse()) { z.t = Math.min(z.t, lim); lim = z.t - lh; }
    for (const z of q) {
      const cov = test && !seen.has(z.id), txt = cov ? '?' : nameOf(z.id), on = z.id === hot || z.id === pick, x = r ? W - 10 : 10, max = small ? W * .38 : Math.min(330, W * .31); let s = txt; while (g.measureText(s).width > max && s.length > 5) s = s.slice(0, -2); if (s !== txt) s += '…'; const w = g.measureText(s).width, e = r ? x - w - 6 : x + w + 6;
      g.strokeStyle = on ? '#ffe9a8' : 'rgba(255,255,255,.42)'; g.lineWidth = on ? 1.6 : 1; g.beginPath(); g.moveTo(e, z.t); g.lineTo(e + (r ? -14 : 14), z.t); g.lineTo(z.x, z.y); g.stroke(); g.fillStyle = z.c; g.beginPath(); g.arc(z.x, z.y, on ? 4.500 : 3.200, 0, 7); g.fill(); g.strokeStyle = '#000'; g.lineWidth = 1; g.stroke();
      g.textAlign = r ? 'right' : 'left'; g.lineWidth = 3.500; g.strokeStyle = 'rgba(0,0,0,.85)'; g.strokeText(s, x, z.t); g.fillStyle = cov ? '#e4c07e' : on ? '#ffe9a8' : '#fff'; g.fillText(s, x, z.t); hits.push({ id: z.id, x0: Math.min(x, e), x1: Math.max(x, e), y0: z.t - lh / 2, y1: z.t + lh / 2 });
    }
  });
}
function loop(now = 0) {
  raf = requestAnimationFrame(loop); if (!open || !M) return; const r = U.stage.getBoundingClientRect(), dp = Math.min(devicePixelRatio || 1, 2);
  if (fly) { const k = Math.min(1, (performance.now() - fly.s) / 550), q = k * k * (3 - 2 * k); cam.position.lerpVectors(fly.p0, fly.p1, q); ctl.target.lerpVectors(fly.t0, fly.t1, q); const d = fly.p0.distanceTo(fly.t0) * (1 - q) + fly.p1.distanceTo(fly.t1) * q; v3.copy(cam.position).sub(ctl.target); if (v3.length() > .001) cam.position.copy(ctl.target).add(v3.setLength(d)); if (k === 1) fly = null; dirty = true; }
  ctl.update(); if (M.tick && M.tick(now)) dirty = true;
  if (cv.width !== Math.round(r.width * dp) || cv.height !== Math.round(r.height * dp)) { R.setPixelRatio(dp); R.setSize(r.width, r.height, false); ov.width = cv.width; ov.height = cv.height; cam.aspect = r.width / Math.max(1, r.height); cam.updateProjectionMatrix(); dirty = true; }
  // checked again whenever the camera has moved since the last check: at once when it rests, four times a second while it turns
  if (M.occlude && (rest || cam.position.distanceToSquared(seenAt) > 1e-6)) { const n = performance.now(); if ((!fly && n - rest > 160 && n - last > 60) || (M.occ && n - last > 250)) { last = n; seenAt.copy(cam.position); if (!fly && n - rest > 160) rest = 0; occl(); dirty = true; } }
  if (!dirty) return; dirty = false; R.render(scene, cam); g.setTransform(dp, 0, 0, dp, 0, 0); tags(r.width, r.height);
}

/* ------------------------------------------------------------------ pointer and quiz */
function under(e) { const r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, near = (z) => z.d ? Math.hypot(z.d.x - x, z.d.y - y) : 0, q = hits.filter((z) => x >= z.x0 && x <= z.x1 && y >= z.y0 && y <= z.y1).sort((a, b) => near(a) - near(b))[0]; if (q) return { id: q.id, x, y }; ray.setFromCamera({ x: x / r.width * 2 - 1, y: 1 - y / r.height * 2 }, cam); for (const k of ray.intersectObject(M.root, true)) { if (!k.object.visible) continue; const cl = k.object.material?.clippingPlanes; if (cl?.length && cl.some((p) => p.distanceToPoint(k.point) < 0)) continue; const id = M.hit(k); if (id && !off.has(id)) return { id, x, y }; } return { id: null, x, y }; }
function tip(u) { const no = !u.id || quiz || (test && !seen.has(u.id)); U.tip.hidden = !!no; if (no) return; U.tip.textContent = nameOf(u.id); U.tip.style.transform = `translate(${Math.min(u.x + 14, U.stage.clientWidth - U.tip.offsetWidth - 8)}px,${Math.max(4, u.y - 34)}px)`; }
function click(u) { if (quiz) return answer(u.id); if (test && u.id) { seen.has(u.id) ? seen.delete(u.id) : seen.add(u.id); hot = u.id; tip(u); return light(); } choose(u.id); }
function startQuiz() { quiz = { ok: 0, all: 0, id: null }; test = false; pick = null; card(); nextQ(); sync(); }
function stopQuiz() { quiz = null; U.ask.hidden = true; pick = null; sync(); }
function nextQ() { const c = M.parts.filter((p) => !off.has(p.id) && !p.noq && !(p._a && !p._a.length)); let p; do p = c[Math.floor(Math.random() * c.length)]; while (c.length > 1 && p.id === quiz.id); quiz.id = p.id; quiz.done = false; pick = null; ask(); light(); }
function ask(msg, cls = '') { U.ask.hidden = false; U.ask.className = 'sask ' + cls; const nx = h('button', { type: 'button', cls: 'gold', onclick: nextQ }, t('sec_next')); nx.hidden = !quiz.done; U.ask.replaceChildren(h('span', {}, t('sec_find')), h('b', {}, nameOf(quiz.id)), h('span', {}, msg || ''), h('small', {}, `${quiz.ok} / ${quiz.all}`), nx); }
function answer(id) { if (quiz.done || !id) return; quiz.done = true; quiz.all++; const ok = id === quiz.id; if (ok) quiz.ok++; pick = quiz.id; const a = best(P(pick)); if (!a) { quiz.done = true; const b = best(P(pick), true); if (b?.n) { const T = ctl.target.clone(), d = cam.position.distanceTo(T); fly = { p0: cam.position.clone(), t0: T, p1: new THREE.Vector3(b.n[0], b.n[1] * .4, b.n[2]).setLength(d).add(T), t1: T.clone(), s: performance.now() }; } } ask(ok ? t('sec_right') : t('sec_wrong', nameOf(id)), ok ? 'ok' : 'no'); light(); }
// the picture as it stands, with its names, on a plain ground
function picture(name) {
  R.render(scene, cam); const c = document.createElement('canvas'), x = c.getContext('2d'), k = cv.width / Math.max(1, cv.clientWidth), hd = Math.round(34 * k); c.width = cv.width; c.height = cv.height + hd * 2; x.fillStyle = '#0b0d11'; x.fillRect(0, 0, c.width, c.height); x.drawImage(cv, 0, hd); x.drawImage(ov, 0, hd);
  const it = menu.items.find((i) => i.id === cur); x.textBaseline = 'middle'; x.fillStyle = '#e4c07e'; x.font = `700 ${17 * k}px system-ui,sans-serif`; x.fillText(`${menu.title()}: ${it.label()}`, 12 * k, hd / 2 + 4 * k); let px = 12 * k; x.font = `600 ${13 * k}px system-ui,sans-serif`;
  for (const [s, q] of [['#e0322b', t('at_o')], ['#2f6fe4', t('at_i')]]) { x.fillStyle = s; x.fillRect(px, c.height - hd * .72, 13 * k, 13 * k); x.fillStyle = '#eef0f3'; x.fillText(q, px + 19 * k, c.height - hd * .72 + 7 * k); px += x.measureText(q).width + 40 * k; }
  x.textAlign = 'right'; x.fillStyle = '#9aa1ab'; x.font = `500 ${10.500 * k}px system-ui,sans-serif`; x.fillText('Prof. Hesham N. Mustafa, 3D Anatomy Atlas · BodyParts3D (CC BY 4.0), Z-Anatomy (CC BY-SA 4.0)', c.width - 10 * k, c.height - hd * .72 + 7 * k);
  c.toBlob((b) => { const a = h('a', { href: URL.createObjectURL(b), download: name }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); }, 'image/png');
}
function events() {
  let d = null; cv.onpointerdown = (e) => { if (ctl.autoRotate) { ctl.autoRotate = false; turned?.(); } d = { x: e.clientX, y: e.clientY }; fly = null; };
  cv.onpointermove = (e) => { if (ctl.autoRotate && e.pointerType === 'mouse') { ctl.autoRotate = false; turned?.(); } if (d) { U.tip.hidden = true; return; } if (!M) return; const u = under(e); if (u.id !== hot) { hot = u.id; light(); } tip(u); cv.style.cursor = u.id ? 'pointer' : 'grab'; };
  cv.onpointerup = (e) => { const q = d; d = null; if (!q || !M || Math.abs(e.clientX - q.x) + Math.abs(e.clientY - q.y) > 6) return; const u = under(e); if (e.pointerType === 'touch') { hot = u.id; tip(u); } click(u); };
  cv.onpointercancel = () => { d = null; }; cv.onpointerleave = () => { hot = null; U.tip.hidden = true; if (M) light(); };
  if (!events.on) { events.on = true; addEventListener('keydown', (e) => { if (!open || /SELECT|TEXTAREA|INPUT/.test(e.target.tagName)) return; if (e.key === 'Escape') { if (quiz) stopQuiz(); else if (pick) { pick = null; card(); sync(); } else close(); } else if (/^n$/i.test(e.key)) U.bN.click(); else return; e.preventDefault(); e.stopImmediatePropagation(); }, true); }
}
