# btsMedia — Behind the Scenes

Each photo or video in this folder becomes one **pool ball** in the Behind the Scenes rack.
A rack holds 15. If you add more, the site makes more racks (Rack 1, Rack 2, …).

- Photos: `.jpg .jpeg .png .webp .gif .avif`
- Videos: `.mp4 .webm .mov .m4v` (short clips, under ~20 MB each, work best on GitHub Pages)
- Order: natural filename order (`01-studio.jpg`, `02-show.mp4`, …). The first file is ball 1, the eighth is the 8-ball.
- Captions come from `manifest.json`. If there's no caption, the filename is used (`03-mix-session.mp4` shows as "Mix Session").

Then run `python3 tools/build_manifests.py`.

The current `manifest.json` lists licensed **Pexels stock placeholders** (remote URLs).
Once the folder has your own files, the build script drops them automatically.
