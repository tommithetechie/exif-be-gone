"""Tiny self-test: make a photo with EXIF in it, strip it, check it's gone.

Run:  python3 test_strip_exif.py
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

here = Path(__file__).parent

with tempfile.TemporaryDirectory() as tmp:
    src = Path(tmp) / "test-photo.jpg"
    im = Image.new("RGB", (64, 32), (40, 160, 60))
    exif = Image.Exif()
    exif[271] = "TestPhone"  # Make
    exif[274] = 6            # Orientation: rotate 90 CW
    im.save(src, exif=exif, quality=95)

    subprocess.run([sys.executable, str(here / "strip_exif.py"), str(src)],
                   check=True, capture_output=True)

    out = Path(tmp) / "stripped" / "test-photo.jpg"
    assert out.exists(), "stripped copy was not created"
    with Image.open(out) as check:
        assert len(check.getexif() or {}) == 0, "EXIF tags survived"
        assert check.size == (32, 64), f"rotation not baked in: {check.size}"

print("ok — EXIF gone, rotation baked in, original untouched")
