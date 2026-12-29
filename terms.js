/* Arabic names beside the English ones, and the search: other names, British spelling, abbreviations and Arabic words lead to the same pictures */
import { lang } from './i18n.js?v=ui57';
let T = null, REV = null; const key = (s) => s.trim().toLowerCase().replace(/s$/, '');
export const load = async () => { if (T) return; try { T = await (await fetch('data-learn/terms-ar.json?v=ui57')).json(); dispatchEvent(new Event('atlasterms')); dispatchEvent(new Event('atlaslang')); } catch { /* the English names stay */ } };
if (lang() === 'ar') load(); new MutationObserver(() => { if (lang() === 'ar') load(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
/* the Arabic name, or nothing in another language */
export const ar = (s, a = '', b = '') => { const x = T && lang() === 'ar' && T[key(s)]; return x ? a + x + b : ''; };
const SYN = [['red blood cell', 'erythrocyte', 'rbc'], ['white blood cell', 'leukocyte', 'leucocyte', 'wbc'], ['platelet', 'thrombocyte'], ['fat', 'adipose', 'adipocyte'], ['esophagus', 'oesophagus'], ['hematoxylin', 'haematoxylin'], ['h&e', 'hematoxylin and eosin'], ['edema', 'oedema'], ['fiber', 'fibre'], ['center', 'centre'],
  ['uterine tube', 'fallopian tube', 'oviduct'], ['adrenal', 'suprarenal'], ['pituitary', 'hypophysis'], ['peyer', 'aggregated lymphoid'], ['glomerulus', 'renal corpuscle'], ['bowman', 'urinary space'], ['rer', 'rough endoplasmic reticulum'], ['ser', 'smooth endoplasmic reticulum'], ['em', 'electron micro'], ['pct', 'proximal convoluted'], ['dct', 'distal convoluted'],
  ['urothelium', 'transitional epithelium'], ['crypt', 'intestinal gland'], ['ground bone', 'compact bone'], ['haversian', 'central canal', 'osteon'], ['meissner', 'tactile corpuscle'], ['pacinian', 'lamellar corpuscle'], ['auerbach', 'myenteric'], ['meissner plexus', 'submucosal plexus'], ['leydig', 'interstitial cell'], ['sertoli', 'sustentacular'],
  ['windpipe', 'trachea'], ['womb', 'uterus'], ['gullet', 'esophagus'], ['nerve cell', 'neuron'], ['muscle cell', 'muscle fiber'], ['thymus', 'hassall', 'thymic'], ['parotid', 'serous salivary'], ['organ of corti', 'spiral organ'], ['kupffer', 'sinusoidal macrophage'], ['islet', 'langerhans'], ['desmosome', 'macula adherens'], ['tight junction', 'zonula occludens'], ['stratum corneum', 'keratin layer']];
const norm = (s) => s.replace(/[\u064b-\u0652\u0640]/g, '').replace(/[أإآ]/g, 'ا').replace(/ى/g, 'ي').replace(/ة/g, 'ه').replace(/(^|\s)ال/g, '$1');
/* a list of alternatives: a picture is found when it holds all the words of any one of them */
export async function expand(q) {
  q = q.trim().toLowerCase(); const out = [q];
  if (/[\u0600-\u06ff]/.test(q)) {
    if (!T) await load(); REV ||= Object.entries(T || {}).map(([e, a]) => [norm(a), e]); const n = norm(q);
    return [...new Set(REV.filter(([a]) => a === n).concat(REV.filter(([a]) => a.includes(n) || (n.length > 4 && n.split(/\s+/).every(x => a.includes(x))))).map(x => x[1]))].slice(0, 8);
  }
  for (const g of SYN) for (const x of g) if (new RegExp(`(^|\\s)${x.replace(/[&]/g, '\\$&')}`).test(q)) for (const y of g) if (y !== x) out.push(q.replace(x, y));
  if (q.length > 4 && /s$/.test(q)) out.push(q.replace(/(ie)?s$/, ''));
  return [...new Set(out)].slice(0, 10);
}
