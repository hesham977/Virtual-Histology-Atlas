// Names on the pictures: hidden until the pointer comes, or all shown. One setting for the four atlases.
const KEY = 'atlas.names'; let v = 'hover'; const read = () => { try { v = localStorage.getItem(KEY) || 'hover'; } catch { /* storage blocked */ } return v; };
export const all = () => read() === 'all';
export const set = (m) => { v = m; try { localStorage.setItem(KEY, m); } catch { /* storage blocked */ } };
