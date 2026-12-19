#!/usr/bin/env python3
"""
Rebuild manifest.json for the media folders used by the site.

  python3 tools/build_manifests.py

- portImages/  -> About-section portrait slideshow
- btsMedia/    -> Behind the Scenes pool-ball rack (photos + videos)

Captions/credits already in a manifest are kept for files that still exist.
Remote (http/https) entries already in btsMedia/manifest.json are dropped as soon
as the folder contains local media, so your own files replace the placeholders.
Run this before every GitHub Pages deploy (Pages has no directory listings,
so the site reads manifest.json there).
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".avif", ".heic", ".HEIC"}
VID = {".mp4", ".webm", ".mov", ".m4v"}

def natural(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]

def caption_from(name):
    base = os.path.splitext(name)[0]
    base = re.sub(r"^\d+[-_ ]*", "", base)
    return re.sub(r"[-_]+", " ", base).strip().title() or name

def build(folder, allow_video):
    path = os.path.join(ROOT, folder)
    os.makedirs(path, exist_ok=True)
    mpath = os.path.join(path, "manifest.json")
    old = {}
    note = ""
    if os.path.exists(mpath):
        try:
            data = json.load(open(mpath, encoding="utf-8"))
            note = data.get("note", "") if isinstance(data, dict) else ""
            items = data.get("items", data) if isinstance(data, dict) else data
            for it in items:
                it = {"src": it} if isinstance(it, str) else it
                old[it["src"]] = it
        except Exception as e:
            print(f"  ! could not read {mpath}: {e}")
    exts = IMG | (VID if allow_video else set())
    files = sorted((f for f in os.listdir(path)
                    if os.path.splitext(f)[1].lower() in exts and not f.startswith(".")), key=natural)
    if files:
        items = []
        for f in files:
            it = dict(old.get(f, {}))
            it["src"] = f
            it["type"] = "video" if os.path.splitext(f)[1].lower() in VID else "image"
            it.setdefault("caption", caption_from(f))
            items.append(it)
    else:
        items = list(old.values())  # keep remote placeholders until real files exist
    json.dump({"note": note, "items": items}, open(mpath, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"  {folder}/manifest.json  ->  {len(items)} item(s)")

if __name__ == "__main__":
    print("Building manifests…")
    build("portImages", allow_video=False)
    build("btsMedia", allow_video=True)
    print("Done.")
