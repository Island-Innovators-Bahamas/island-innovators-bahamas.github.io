"""Make the small WebP copies of each photo that the pages load.

    pip install pillow
    python scripts/make_web_photos.py

Reads assets/images/photos/, writes assets/images/photos/web/NAME-WIDTH.webp,
and skips copies that already exist. Originals are never changed.
"""
from pathlib import Path
from PIL import Image, ImageOps

SRC = Path(__file__).resolve().parent.parent / "assets/images/photos"
OUT = SRC / "web"
WIDTHS = (560, 1080, 1920)

OUT.mkdir(exist_ok=True)
for photo in sorted(SRC.iterdir()):
    if photo.suffix.lower() not in (".jpg", ".jpeg", ".png"):
        continue
    with Image.open(photo) as im:
        icc = im.info.get("icc_profile")
        im = ImageOps.exif_transpose(im).convert("RGB")
        for w in sorted({min(w, im.width) for w in WIDTHS}):
            out = OUT / f"{photo.stem}-{w}.webp"
            if out.exists():
                continue
            small = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            small.save(out, quality=78, method=6, icc_profile=icc)
            print(out.name, out.stat().st_size // 1024, "KB")
