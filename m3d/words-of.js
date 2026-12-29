// Words, names and texts of the 3D models in the language of the page
import { lang } from '../i18n.js?v=ui56';
import { W } from './words.js?v=ui56';
const ORDER = ['en', 'fr', 'es', 'pt', 'de', 'ar', 'zh', 'ja', 'ko', 'hi']; let TXT = {}, got = 'en';
export async function load() { const l = lang(); if (l === got) return; TXT = {}; got = l; if (l !== 'en' && ORDER.includes(l)) try { TXT = await (await fetch(`data-m3d/txt/${l}.json?v=ui56`)).json(); } catch { got = 'en'; } }
export const t = (k, a) => { const w = W[k]; let s = w ? w[Math.max(0, ORDER.indexOf(lang()))] || w[0] : k; return a === undefined ? s : s.replace('{0}', a); };
export const tx = (s) => TXT[s] || s;
export const dn = tx;
