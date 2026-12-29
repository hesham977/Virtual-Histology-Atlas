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

## Normal and pathology (ui49)
The 57 pathology pictures in `data-patho/` come from Wikimedia Commons. All were resized; three were cropped (marked as adapted). Texts, comparisons and named points are original.

- Barrett oesophagus: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_Barrett's_esophagus,_original.jpg>
- Eosinophilic oesophagitis: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Eosinophilic_esophagitis_-_very_high_mag.jpg>
- Signet ring cell carcinoma of the stomach: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Signet_ring_cell_carcinoma_-_high_mag.jpg>
- Coeliac disease: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Celiac_disease_-_high_mag.jpg>
- Crohn disease of the colon: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Crohn's_disease_-_colon_-_high_mag.jpg>
- Severe ulcerative colitis: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_severe_ulcerative_colitis.jpg>
- Tubular adenoma of the colon: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Tubular_adenoma_2_intermed_mag.jpg>
- Adenocarcinoma of the caecum: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Cecal_adenocarcinoma.jpg>
- Acute appendicitis: Department of Pathology, Calicut Medical college, CC BY-SA 4.0, <https://commons.wikimedia.org/wiki/File:Acute_appendicitis_High_Power.jpg>
- Fatty liver (macrovesicular steatosis): Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Periportal_hepatosteatosis_intermed_mag.jpg>
- Cirrhosis of the liver: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Cirrhosis_high_mag.jpg>
- Cholesterolosis of the gallbladder: K C Geetika, Talwar OP, CC BY 4.0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_cholesterolosis.jpg>
- Acute pneumonia: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Acute_pneumonia_--_intermed_mag.jpg>
- Emphysema: Calicut Medical College, CC BY-SA 4.0, <https://commons.wikimedia.org/wiki/File:Emphysema_Lung_4x.jpg>
- Small cell carcinoma of the lung: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_small_cell_carcinoma.jpg>
- Atherosclerosis of a coronary artery: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:RCA_atherosclerosis.jpg>
- Giant cell (temporal) arteritis: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Giant_cell_arteritis_--_intermed_mag.jpg>
- Myocardial infarction: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:MI_with_contraction_bands_high_mag.jpg>
- Sickle cell anaemia: Keith Chambers, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Sickle_Cell_Blood_Smear.JPG>
- Hypersegmented neutrophil: Bobjgalindo, CC BY-SA 4.0, <https://commons.wikimedia.org/wiki/File:Hypersegmented_PMN.JPG>
- Acute myeloid leukaemia (marrow smear): Paulo Henrique Orlandi Mourao, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Myeloblast_with_Auer_rod_smear_2010-01-27.JPG>
- Chronic lymphocytic leukaemia: Mary Ann Thompson, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Chronic_lymphocytic_leukemia.jpg>
- Tuberculosis of a lymph node: Department of Pathology, Calicut Medical College, CC BY-SA 4.0, <https://commons.wikimedia.org/wiki/File:Tuberculous_lymph_node_with_caseating_granuloma_4X.jpg>
- Hodgkin lymphoma: Calicut Medical College, CC BY-SA 4.0, <https://commons.wikimedia.org/wiki/File:Hodgkin's_lymphoma_40X.jpg>
- Follicular lymphoma: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Follicular_lymphoma_--_low_mag.jpg>
- Diabetic nephropathy: Doc.mari, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Diabetic_nephropathy.jpg>
- Crescentic glomerulonephritis: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Crescentic_glomerulonephritis_-_high_mag.jpg>
- Membranous nephropathy (silver stain): Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Membranous_nephropathy_-_mpas_-_very_high_mag.jpg>
- Clear cell renal cell carcinoma: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Clear_cell_renal_cell_carcinoma_high_mag.jpg>
- Papillary urothelial carcinoma of the bladder: CoRus13, CC0, <https://commons.wikimedia.org/wiki/File:Papillary_urothelial_carcinoma_(high-grade),_low_mag.jpg>
- Graves disease: Librepath, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Graves_disease_--_high_mag.jpg>
- Hashimoto thyroiditis: Librepath, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Hashimoto_thyroiditis_-_alt_--_very_low_mag.jpg>
- Papillary thyroid carcinoma: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_papillary_thyroid_cancer_in_a_thyroglossal_cyst,_high_magnification.jpg>
- Phaeochromocytoma: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_pheochromocytoma.jpg>
- Parathyroid adenoma: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_parathyroid_adenoma.jpg>
- Psoriasis: Jenny Giang, Marc A. J. Seelen, Martijn B. A. van Doorn, Robert Rissmann,Errol P. Prens and Jeffrey Damman, CC BY 4.0, <https://commons.wikimedia.org/wiki/File:Micrograph_of_psoriasis_vulgaris.jpg>
- Bullous pemphigoid: Jenny Giang, Marc A. J. Seelen, Martijn B. A. van Doorn, Robert Rissmann,Errol P. Prens and Jeffrey Damman, CC BY 4.0, <https://commons.wikimedia.org/wiki/File:Micrograph_of_bullous_pemphigoid.jpg>
- Pemphigus vulgaris: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Pemphigus_vulgaris_-_high_mag.jpg>
- Squamous cell carcinoma of the skin: Valerie R. Yanofsky, Stephen E.Mercer, and Robert G. Phelps, CC BY 4.0, <https://commons.wikimedia.org/wiki/File:Micrograph_of_well-differentiated_and_invasive_squamous-cell_carcinoma.jpg>
- Malignant melanoma in situ: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Malignant_melanoma_in_situ_--_high_mag.jpg>
- Osteosarcoma: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Osteosarcoma_-_high_mag.jpg>
- Gout: tophus: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Gouty_tophus_-_intermed_mag.jpg>
- Duchenne muscular dystrophy: Edwin P. Ewing Jr., CDC, Public domain, <https://commons.wikimedia.org/wiki/File:Duchenne-muscular-dystrophy.jpg>
- Alzheimer disease: amyloid plaque: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_amyloid_plaque_in_Alzheimer's_disease.jpg>
- Alzheimer disease: neurofibrillary tangles: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_neurofibrillary_tangles_in_Alzheimer's_disease.jpg>
- Parkinson disease: Lewy body: Tulemo, CC BY-SA 4.0, <https://commons.wikimedia.org/wiki/File:Lewy_body_in_the_substantia_nigra_from_a_person_with_Parkinson's_disease.jpg>
- Multiple sclerosis: demyelinated plaque: Marvin 101, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:MS_Demyelinisation_KB_10x.jpg>
- Glioblastoma: Jensflorian, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:GBM_pseudopalisading_necrosis.jpg>
- Schwannoma: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Schwannoma_-_Antoni_A_and_B_-_intermed_mag.jpg>
- Benign prostatic hyperplasia: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Nodular_hyperplasia_of_the_prostate.jpg>
- Adenocarcinoma of the prostate: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Prostate_adenocarcinoma_2_high_mag_hps.jpg>
- Seminoma of the testis: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_seminoma,_intermediate_magnification.jpg>
- Cervical intraepithelial neoplasia (CIN 3): KGH, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Cervical_intraepithelial_neoplasia_(4)_CIN3.jpg>
- Endometrial hyperplasia: Nephron, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Simple_endometrial_hyperplasia_-_low_mag.jpg>
- Leiomyoma (fibroid) of the uterus: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_a_leiomyoma_with_fascicular_growth.jpg>
- Hydatidiform mole: KGH, CC BY-SA 3.0, <https://commons.wikimedia.org/wiki/File:Hydatidiform_mole_(1)_complete_type.jpg>
- Invasive ductal carcinoma of the breast: Mikael Häggström, CC0, <https://commons.wikimedia.org/wiki/File:Histopathology_of_invasive_ductal_carcinoma_of_the_breast.jpg>

The question bank had 416 questions in ui49; since ui55 it has 800.

## 3D models (ui51)

`data-m3d/`: lung alveoli, liver lobule, intestinal wall, nephron, cochlea and organ of Corti. Schematic models made for this atlas by Prof. Hesham N. Mustafa; all rights reserved. `vendor/`: three.js, MIT licence (`vendor/LICENSE-three.txt`).

## Additions of ui53

3D models of the blood–air barrier and of the hepatic sinusoid, topics 11.22 (lung lobule, acinus and lymphatics, with its drawing `data-les/img/lung-lobule.webp`) and 12b.25 (portal canal, bile ductule and sublobular vein). Models and drawing were made for this atlas by formulas (`tools/m3d/`); they are schematic and not to scale between parts. All rights reserved. A part of a model can be opened by address, for example `#model=sinus.stel`; the 3D Anatomy Atlas uses these addresses.

## Additions of ui55

**Whole slides and calibrated pictures.** 43 whole slides of human tissue (`data-wsi/`, shown in the virtual microscope) and 631 pictures cut from them (`data-histo/img/g_*.webp`): Genotype-Tissue Expression (GTEx) Project, distributed by the National Cancer Institute Imaging Data Commons, collection GTEx, **CC BY 4.0**, <https://doi.org/10.5281/zenodo.11099099>. The full slides are read at viewing time from the public archive of the Imaging Data Commons; this site keeps an overview of each slide and an index of its tiles. Changes: fields chosen, cut out, reduced and compressed; names and pointers added. The scale bars use the pixel size stored with each slide. Other pictures have no scale bar, because their sources give no calibration. GTEx, the NIH and the NCI have not reviewed or endorsed this atlas.

**Virtual microscope.** OpenSeadragon, BSD 3-Clause licence (`vendor/openseadragon-LICENSE.txt`).

**Made for this atlas:** 22 further schematic 3D models (`data-m3d/`, now 30; not to scale), 384 further questions with a reason for every option (now 800), 39 further clinical cases (now 80), 64 OSPE stations, 39 comparisons, learning objectives, and the Arabic names and texts. They were written with the help of an AI assistant under the direction of Prof. Hesham N. Mustafa. All rights reserved.

## Additions of ui56

**University of Michigan virtual slides.** The slide box of the virtual microscope lists 403 more slides (263 light, 140 electron microscope; `data-wsi/michigan.json`). They are shown live from the server of the University of Michigan (<https://histologyslides.med.umich.edu/>), in its own viewer inside a frame. For a fast first view, one reduced picture (longest side 3200 pixels) of 388 of these slides is kept in [Virtual-Histology-Atlas-2](https://github.com/hesham977/Virtual-Histology-Atlas-2) (`data-wsi/um/`), under the same licence, CC BY-NC-SA 4.0; the slides of the other universities named below are not copied. Small previews (`data-wsi/box/`) and the short lists of structures were made from the slides and from the Michigan Histology Laboratory Manual (M. Hortsch, 2026). © Regents of the University of Michigan, **CC BY-NC-SA 4.0**, <https://histology.medicine.umich.edu/>. Some slides come from the University of California San Francisco, Duke University, Drexel University and Western University through the same collection. Changes: names shortened, Arabic names added, previews reduced and cropped. These previews and lists are shared under the same licence. Commercial use and the training of commercial AI models need permission of the University of Michigan.

The slide box also links to other collections, which open on their own websites.
