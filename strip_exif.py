#!/usr/bin/env python3
"""
strip_exif.py — remove EXIF / GPS / metadata from phone photos.

What it does:
  - Bakes in the photo's rotation first (phone photos often only *say*
    "rotate me" in the EXIF tag — stripping without baking would leave
    them sideways)
  - Saves a clean copy with NO EXIF, GPS, XMP, comment, or embedded
    thumbnail metadata
  - NEVER touches your originals — copies go to a `stripped/` folder
    next to them (or keep the same name in that folder)

Usage:
  python3 strip_exif.py photo.jpg
  python3 strip_exif.py photo1.jpg photo2.jpg
  python3 strip_exif.py ~/Pictures/bliss-folder/
  python3 strip_exif.py --in-place-already-copied photo.jpg   # not recommended

Needs: Pillow  ->  python3 -m pip install Pillow
Works on: macOS, Windows, Linux. JPEG, PNG, and WebP in; same format out.
"""

import sys
from pathlib import Path

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow isn't installed yet. Run:  python3 -m pip install Pillow")

SUPPORTED = {".jpg", ".jpeg", ".png", ".webp"}


def strip_one(src: Path, out_dir: Path) -> None:
    with Image.open(src) as im:
        before_tags = len(im.getexif() or {})

        # 1. Physically rotate/flip the pixels to match the EXIF
        #    orientation tag, *before* we throw that tag away.
        im = ImageOps.exif_transpose(im)

        # 2. Rebuild a fresh image from raw pixels only. This drops
        #    EXIF, GPS, XMP, comments, and the embedded thumbnail.
        clean = Image.new(im.mode, im.size)
        clean.putdata(list(im.getdata()))

        # Keep the colour profile (it carries no location/personal data,
        # and dropping it can shift colours on phone photos).
        icc = im.info.get("icc_profile")

        out_dir.mkdir(parents=True, exist_ok=True)
        dest = out_dir / src.name

        save_kwargs = {}
        if src.suffix.lower() in {".jpg", ".jpeg"}:
            if clean.mode in ("RGBA", "P"):
                clean = clean.convert("RGB")
            save_kwargs = {"quality": 95, "optimize": True}
        if icc:
            save_kwargs["icc_profile"] = icc

        # No exif= argument is passed on purpose — nothing to write.
        clean.save(dest, **save_kwargs)

    # 3. Verify the copy really is clean.
    with Image.open(dest) as check:
        after_tags = len(check.getexif() or {})
    size_kb = dest.stat().st_size // 1024
    print(f"{src.name}: EXIF tags {before_tags} -> {after_tags}  ({size_kb} KB)  ->  {dest}")


def collect(paths):
    files = []
    for p in paths:
        path = Path(p).expanduser()
        if path.is_dir():
            files += [f for f in sorted(path.iterdir())
                      if f.suffix.lower() in SUPPORTED and f.is_file()]
        elif path.suffix.lower() in SUPPORTED:
            files.append(path)
        else:
            print(f"skipping (not a supported image): {path}")
    return files


def main(argv):
    if not argv or argv[0] in {"-h", "--help"}:
        print(__doc__)
        return
    files = collect(argv)
    if not files:
        print("No images found to strip.")
        return
    for f in files:
        strip_one(f, f.parent / "stripped")
    print(f"\nDone — {len(files)} clean cop{'y' if len(files) == 1 else 'ies'} in the 'stripped' folder(s). Originals untouched.")


if __name__ == "__main__":
    main(sys.argv[1:])
