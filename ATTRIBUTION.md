# Attribution

## Histology atlas (website only)

The Histology tab (`data-histo/`) uses images, label overlays and descriptions from
**Digital Histology**, Virginia Commonwealth University (project directors Alice S. Pakurar, Ph.D. and John W. Bigbee, Ph.D.;
https://digitalhistology.org), licensed under the
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-nc-sa/4.0/).

Changes made: some descriptions and label names were corrected against textbooks (list in `tools/histo/fix_text.py`), labels that only pointed to another page were removed; images resized to 1440 px wide and re-encoded as WebP; each image's label overlays cropped and packed into one
sheet; thumbnails generated. Each image in the atlas links to its original page.

Images that Digital Histology credits to other institutions are **not** included, because their copyright stays with those owners,
except images from the University of Michigan Histology collection, which is itself licensed CC BY-NC-SA 4.0.

### Michigan SecondLook Histology

Also in the Histology tab: review slides from **Michigan SecondLook™ Histology** (Michael Hortsch, Ph.D., University of Michigan Medical School;
https://sites.google.com/umich.edu/secondlook-anki/home). Light micrographs are from the Michigan Virtual Microscopy Slide Collection
(Learning Resource Center – Office of Medical Education and the Department of Cell and Developmental Biology, University of Michigan Medical School),
and images and content by Dr. Michael Hortsch are licensed under the
[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-nc-sa/4.0/).

Changes made: each slide's first frame is shown as the image, and the colored marks and answers of each later frame are cut out as
separate label layers; questions, answers and descriptions were rewritten and checked for this atlas.

A further 123 slides (mostly electron micrographs) were added after Dr. Hortsch confirmed by e-mail on 22 December 2026 that they may be used under the same
CC BY-NC-SA licence: electron micrographs by Dr. Johannes A. G. Rhodin and images by Drs. A. K. Christensen, Y. Raphael, L. A. Beyer, D. Sorensen, J. Hayes and S.-K. Kim
(all University of Michigan), and images by Dr. S. Rosen, University of California, San Francisco (UCSF). The owner is named under each of these images.
Copyright of the Michigan material: The Regents of the University of Michigan.

Slides with images owned by other people or institutions (for example A. Forge/UCL Ear Institute, R. C. Wagner/University of Delaware, T. Fujita/Niigata University,
Dartmouth College Electron Microscope Facility, D. Casellas/Montpellier, and the Universities of Tasmania, Iowa and Drexel) are **not** included.

### Michigan Histology and Virtual Microscopy

1240 images come directly from the **Michigan Histology and Virtual Microscopy Learning Resources** (https://histology.medicine.umich.edu/), © The Regents of the University of Michigan,
used under CC BY-NC-SA 4.0 with the permission of Dr. Michael Hortsch (e-mail of 22 December 2026): light micrographs of the laboratory manual, 140 plates of electron and light micrographs by
Dr. Johannes A. G. Rhodin, overviews of whole virtual slides, and 436 close-ups cut from the high-resolution slides. Slides from UCSF are credited to Dr. S. Rosen. The owner is named and the source page linked under each image.
Changes: images were resized, slides cropped to the section or to a detail, arrows and names were added to the close-ups and to 621 of the other images (not to the Rhodin plates, whose names are already printed on them), and titles and descriptions were written for this atlas.
Slides of Drexel University, Duke University and Western University are **not** included.

### Wikimedia Commons micrographs

924 further micrographs come from Wikimedia Commons. Each keeps its own licence (CC0, public domain, CC BY or CC BY-SA) and is **not**
covered by the CC BY-NC-SA 4.0 terms above. Author, licence and source page are shown under each image and listed in `COMMONS-CREDITS.md`.
Changes: images were resized; on 835 of them arrows and structure names were added for this atlas (shown as "adapted" under the image),
and about 75 titles were corrected.
Changes made: resized to at most 1280 px and re-encoded as WebP; titles written or translated into English.
The short descriptions under these images were written for this atlas; where they differ from the source page, the text says so.

### Open-access articles

7 pictures of Merkel cells come from two open-access articles, each licensed
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). They were cropped and resized, and arrows were added:
Kervarrec T, et al. Histogenesis of Merkel Cell Carcinoma: A Comprehensive Review. *Front Oncol* 2019;9:451. https://doi.org/10.3389/fonc.2019.00451
García-Mesa Y, et al. Involvement of Cutaneous Sensory Corpuscles in Non-Painful and Painful Diabetic Neuropathy. *J Clin Med* 2021;10(19):4609. https://doi.org/10.3390/jcm10194609

### Human Protein Atlas

549 labelled images (H&E sections and cell immunofluorescence) are from the Dictionary of the **Human Protein Atlas** (https://www.proteinatlas.org),
licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Image credit: Human Protein Atlas.
Reference: Uhlén M et al. Tissue-based map of the human proteome. *Science* 2015;347:1260419. Each image links to its dictionary page.

Changes made: regions cropped from the slides and re-encoded as WebP; annotation outlines and arrows redrawn at the published positions, arrows sometimes
turned around their tip so that names do not overlap; a few label spellings standardised (for example "seminiferous tubules" for "seminiferous ducts").

This material is non-commercial. It is served only on the free website and is **not** part of the paid offline app.
Everything in `data-histo/` is shared under CC BY-NC-SA 4.0, except the Wikimedia Commons, open-access article and Human Protein Atlas images, which keep their own licences.
Build scripts: `tools/histo/`.

## Lectures (`data-les/`)

Notes and tables of the lectures: original text written for this atlas, © 2026 Prof. Hesham N. Mustafa. The pictures shown beside them are the pictures of this atlas; each keeps its own licence and credit, which is printed under the notes. In the lecture view the arrows and outlines of the labels are recoloured and joined to their names by lines.

- All pictures in `data-les/img/` were drawn for this atlas.

## Checking

- ui46: a random sample of 300 items (200 pictures with their arrows, 60 questions, 40 lecture topics) was checked item by item; doubtful points were looked up in Junqueira 17e. Four corrections: the arrow to the capsule of a lymph node, a bronchus labeled as bronchioles, the thickness of paraffin sections (3–10 µm) and the comparison of dentin and cementum with bone.

## Self-test (ui48)
On 196 pictures the names are printed in the original picture. The covers of the self-test only lie over these names; the pictures are unchanged. Names with arrows were added to 16 further pictures for this atlas.
