#!/usr/bin/env python
"""HBX Solar — one-shot image optimiser.

Why: the static export ships several multi-megabyte source images (some 4800px
wide hero files, 7 MB webp / 6 MB PNG). They were never resized or re-encoded for
web delivery, which makes the site crawl on mobile and slow networks.

What it does
------------
* Resizes every oversized raster image to a sane max dimension (keeps aspect).
* Re-encodes WEBP / JPEG *in place* (same filename) at a sensible quality.
* Converts heavy *photo* PNGs (no transparency) to WEBP at the same basename,
  removes the original .png and rewrites every reference to it across the whole
  site (all .html/.htm files + the _v4_build.py source of truth).
* PNGs with transparency (logos / icons) are only resized + re-optimised.

Idempotent: already-processed paths are recorded in _optimized_images.json and
skipped on re-run, so running it twice is safe and a no-op.
"""
import os
import sys
import io
import json
from urllib.parse import quote

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow is required:  python -m pip install Pillow")

ROOT = os.path.dirname(os.path.abspath(__file__))
UPLOADS = os.path.join(ROOT, "wp-content", "uploads")
MANIFEST = os.path.join(ROOT, "_optimized_images.json")

THRESHOLD = 300 * 1024     # only touch files larger than this
MAX_DIM = 1920             # longest side cap (retina-safe for full-width art)
WEBP_Q = 80
JPEG_Q = 82

Image.MAX_IMAGE_PIXELS = None  # a few sources are very large

processed = set()
if os.path.exists(MANIFEST):
    try:
        with open(MANIFEST, "r", encoding="utf-8") as fh:
            processed = set(json.load(fh).get("processed", []))
    except Exception:
        processed = set()

# basename variations that need rewriting:  ("name.png", "name.webp")
renames = []          # list of (old_basename, new_basename)
stats = {"resized": 0, "png2webp": 0, "reencoded": 0, "skipped": 0,
         "before": 0, "after": 0}


def has_alpha(im):
    if im.mode in ("RGBA", "LA"):
        return True
    if im.mode == "P" and "transparency" in im.info:
        return True
    return False


def optimize(path):
    rel = os.path.relpath(path, ROOT).replace("\\", "/")
    if rel in processed:
        stats["skipped"] += 1
        return
    try:
        size = os.path.getsize(path)
    except OSError:
        return
    if size < THRESHOLD:
        return

    ext = os.path.splitext(path)[1].lower()
    name = os.path.basename(path)
    try:
        im = Image.open(path)
        im.load()
    except Exception as exc:                       # unreadable / not an image
        print("  ! skip (unreadable):", name, exc)
        return

    w, h = im.size
    scale = min(1.0, MAX_DIM / max(w, h))
    if scale < 1.0:
        im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))),
                       Image.LANCZOS)
        stats["resized"] += 1

    before = size
    try:
        if ext == ".webp":
            out = im if has_alpha(im) else im.convert("RGB")
            out.save(path, "WEBP", quality=WEBP_Q, method=6)
            stats["reencoded"] += 1
        elif ext in (".jpg", ".jpeg"):
            im.convert("RGB").save(path, "JPEG", quality=JPEG_Q,
                                   optimize=True, progressive=True)
            stats["reencoded"] += 1
        elif ext == ".png":
            if has_alpha(im):
                buf = io.BytesIO()
                im.save(buf, "PNG", optimize=True, compress_level=9)
                if buf.tell() > 800 * 1024:
                    # heavy photo that merely carries an alpha channel ->
                    # WebP (supports transparency) is far smaller.
                    newpath = os.path.splitext(path)[0] + ".webp"
                    im.save(newpath, "WEBP", quality=WEBP_Q, method=6)
                    os.remove(path)
                    renames.append((name, os.path.basename(newpath)))
                    stats["png2webp"] += 1
                    path = newpath
                else:
                    with open(path, "wb") as fh:
                        fh.write(buf.getvalue())
                    stats["reencoded"] += 1
            else:
                newpath = os.path.splitext(path)[0] + ".webp"
                im.convert("RGB").save(newpath, "WEBP", quality=WEBP_Q, method=6)
                os.remove(path)
                renames.append((name, os.path.basename(newpath)))
                stats["png2webp"] += 1
                path = newpath
        else:
            return
    except Exception as exc:
        print("  ! skip (encode failed):", name, exc)
        return

    after = os.path.getsize(path)
    stats["before"] += before
    stats["after"] += after
    processed.add(rel)
    if rel.endswith(".png"):
        processed.add(rel[:-4] + ".webp")
    print("  %-58s %6.2f -> %6.2f MB" % (name[:58], before / 1048576,
                                          after / 1048576))


def rewrite_references():
    """Point every .png reference at its new .webp sibling."""
    if not renames:
        return 0
    # build literal + url-encoded replacement pairs
    pairs = []
    for old, new in renames:
        pairs.append((old, new))                     # literal (rare)
        pairs.append((quote(old, safe=""), quote(new, safe="")))   # rawurlencoded
        pairs.append((quote(old), quote(new)))       # encoded, '/' safe
    # de-dupe
    pairs = list(dict.fromkeys(pairs))

    targets = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        if any(seg in dirpath for seg in (".git", "node_modules")):
            continue
        for fn in filenames:
            if fn.endswith((".html", ".htm", ".py", ".css", ".js", ".json")):
                targets.append(os.path.join(dirpath, fn))

    touched = 0
    for tp in targets:
        try:
            with open(tp, "r", encoding="utf-8", errors="ignore") as fh:
                text = fh.read()
        except OSError:
            continue
        orig = text
        for old, new in pairs:
            if old in text:
                text = text.replace(old, new)
        if text != orig:
            with open(tp, "w", encoding="utf-8") as fh:
                fh.write(text)
            touched += 1
            print("  ~ rewrote refs in", os.path.relpath(tp, ROOT))
    return touched


def main():
    if not os.path.isdir(UPLOADS):
        sys.exit("uploads dir not found: " + UPLOADS)
    print("HBX image optimiser — scanning", UPLOADS)
    for dirpath, _dirnames, filenames in os.walk(UPLOADS):
        for fn in sorted(filenames):
            if os.path.splitext(fn)[1].lower() in (".webp", ".png", ".jpg", ".jpeg"):
                optimize(os.path.join(dirpath, fn))

    print("\nRewriting references ...")
    touched = rewrite_references()

    mb = lambda n: round(n / 1048576, 2)
    print("\nDone. %d images optimised (%d png->webp, %d resized, %d re-encoded)."
          % (stats["png2webp"] + stats["reencoded"], stats["png2webp"],
             stats["resized"], stats["reencoded"]))
    print("   Bytes: %s MB -> %s MB   |   references rewritten in %d files"
          % (mb(stats["before"]), mb(stats["after"]), touched))

    with open(MANIFEST, "w", encoding="utf-8") as fh:
        json.dump({"processed": sorted(processed)}, fh, indent=0)


if __name__ == "__main__":
    main()
