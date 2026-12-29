// Virtual Histology Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* The button "3D models": the stage and three.js are loaded at the first use. Address: #model=nephron, with one part shown: #model=nephron.glom */
import { t } from '../i18n.js?v=ui57';
let wait = null; const load = () => (wait ??= Promise.all([import('./stage3d.js?v=ui57'), import('./models3d.js?v=ui57'), import('./words-of.js?v=ui57')]).then(([st, md, w]) => { st.init({ error: (e) => console.error(e) }); return { st, md, w }; }).catch((e) => { wait = null; throw e; }));
export async function open(id, part) { const { st, md, w } = await load(); await w.load(); await st.show(md.menu(), id); if (part) st.pickPart(part); }
const hash = () => { const m = /^#model=([a-z0-9]+)(?:\.(\w+))?$/.exec(location.hash); if (m) open(m[1], m[2]).catch(console.error); };
addEventListener('hashchange', hash); hash(); document.querySelector('#goM3').onclick = () => open().catch(console.error);
export async function lang() { if (!wait) return; const { st, w } = await wait; await w.load(); st.langChanged(); }
export const label = () => t('m3_btn');
