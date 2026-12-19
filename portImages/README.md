# portImages

Images in this folder rotate in the **About** portrait frame (crossfade every ~4.5s).

1. Drop `.jpg / .png / .webp / .gif` files here (portrait 4:5 looks best). Files are shown in natural filename order: `01-…`, `02-…`, …
2. Run `python3 tools/build_manifests.py` from the `pool-hall` folder to refresh `manifest.json`.

Running locally with `python3 -m http.server`? The site reads the folder listing directly, so new files show up without step 2.
On GitHub Pages it uses `manifest.json`, so run step 2 before you push.
