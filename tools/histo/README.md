# Histology atlas build

1. Download the Digital Histology page list (WordPress REST API, `/wp-json/wp/v2/pages`) and each page's HTML.
2. Parse base images and label overlays; drop images whose "Image source" overlay names another institution (Michigan excepted).
3. `python3 build_histo.py keep.json IMG_DIR OUT_DIR` — resized WebP images and packed label sheets.
4. `python3 index_histo.py pages.json keep.json OUT_DIR` — index.json, one JSON per chapter, thumbnail sheets.

Licence of the output: CC BY-NC-SA 4.0 (see ATTRIBUTION.md). Website only.
