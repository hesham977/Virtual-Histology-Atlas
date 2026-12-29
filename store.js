/* Where the pictures of a chapter are kept. GitHub Pages allows 1 GB for a site, so the pictures of the largest chapters are in a second
   repository, Virtual-Histology-Atlas-2, on the same address. Texts, names and thumbnails of all chapters stay here. */
const FAR = new Set(['organs_digestive', 'organs_reproductive']), TWO = '../Virtual-Histology-Atlas-2/';
export const store = (chapter) => FAR.has(chapter) ? `${TWO}data-histo/` : 'data-histo/';
/* A reduced copy of a slide of the University of Michigan, for a fast first view. Slides that other universities lent to that collection are not copied. */
export const fast = (s) => /^\/(UCSF|Duke|Drexel|Western)/.test(s.u) ? '' : `${TWO}data-wsi/um/${s.id}.webp`;
