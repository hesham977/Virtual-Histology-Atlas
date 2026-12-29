# Virtual Histology Atlas

Free, non-commercial histology atlas by Prof. Hesham N. Mustafa: **5,000 light and electron micrographs, most of them labelled,** in 21 chapters,
from cells and basic tissues to every organ system. Labels appear on demand, images zoom and pan, and a self-test asks you to name
the highlighted structure. Interface in 10 languages.

- **Virtual microscope:** 446 whole slides in one searchable box. 43 human slides (GTEx) with stepless zoom, a true scale bar, a measuring tool and named structures; 403 slides of the University of Michigan, light and electron microscope, shown live from its server.
- **30 schematic 3D models**, 800 questions, 80 clinical cases and 64 timed OSPE stations.
- **Learning path:** objectives for each chapter, linked to its lectures, slides, models and questions. Progress is kept only in the browser of the student.
- **Comparison:** 49 ready pairs (H&E beside a special stain, light beside electron microscope, structures that are easily confused) or any two pictures.
- **Teaching mode** for the lecture hall, Arabic names beside the English ones, and a search that knows synonyms and Arabic words.

Direct addresses: `#image=organs_urinary.12`, `#chapter=organs_urinary`, `#slides`, `#slides=organs_eye`, `#slide=kidcortex.1`, `#slide=m150`, `#model=nephron`, `#lecture=13.4`, `#path`, `#compare=4`, `#ospe`.

Live site: https://hesham977.github.io/Virtual-Histology-Atlas/  
Companion sites: [3D Anatomy Atlas](https://hesham977.github.io/Anatomy-Atlas/) · [Virtual Embryology Atlas](https://hesham977.github.io/Virtual-Embryology-Atlas/) · [Virtual Radiology Atlas](https://hesham977.github.io/Virtual-Radiology-Atlas/)

Pictures of the Digestive and Reproductive chapters are kept in [Virtual-Histology-Atlas-2](https://github.com/hesham977/Virtual-Histology-Atlas-2), because GitHub Pages allows 1 GB for a site; `store.js` says which chapters.

## Licences
- University of Michigan slides (shown from its server; previews and lists in `data-wsi/box/`, `data-wsi/michigan.json`): **CC BY-NC-SA 4.0**.
- Whole slides and the pictures cut from them (`data-wsi/`, `data-histo/img/g_*`): GTEx Project, NCI Imaging Data Commons, **CC BY 4.0**. Virtual microscope: OpenSeadragon, BSD 3-Clause.
- Images, labels and descriptions (`data-histo/`): Digital Histology, Virginia Commonwealth University
  (A. S. Pakurar, J. W. Bigbee), **CC BY-NC-SA 4.0**, adapted — see [ATTRIBUTION.md](ATTRIBUTION.md).
  This folder is shared under the same licence. Non-commercial use only.
- Questions and clinical cases: all rights reserved, use by written permission. Code (`*.js`, `*.css`, `*.html`, `tools/`): GNU AGPL 3.0. See [LICENSE](LICENSE).
