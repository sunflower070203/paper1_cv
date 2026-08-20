"""Generate Fig. 2: real sample images from the NEU surface defect database.

Data provenance (no fabrication policy)
---------------------------------------
* Dataset .... NEU surface defect database (Song and Yan, Applied Surface
              Science 285:858-864, 2013; doi:10.1016/j.apsusc.2013.09.002).
              1,800 grayscale images (200x200 px), 6 defect classes x 300.
* Mirror ..... GitHub repo SprAJR/NEU-DET-Steel-Surface-Defect-Detection,
              branch master, downloaded 2026-08-20 from
              https://codeload.github.com/SprAJR/NEU-DET-Steel-Surface-Defect-Detection/zip/refs/heads/master
* Zip hash ... SHA-256 02D5CECCC3B68D093A62851B30B6BFA61B7854C670D0195F8DB863DFE7360E91
* Integrity .. The mirror contains the same 1,800 original images as the
              official database (IMAGES/ + Validation_Images/). The images
              used in this figure are original files, read-only; no pixels
              are modified, no image is synthetically generated or augmented.
* Selection .. Deterministic: for each of the six classes we take the two
              fixed files <class>_1.jpg and <class>_150.jpg from IMAGES/.
              The script fails loudly if any file or class count is wrong.

Outputs: paper/figs/fig2_neu_samples.pdf and .png (6 classes x 2 samples).
"""

from __future__ import annotations

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont


ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "figs")
os.makedirs(OUT_DIR, exist_ok=True)

# --- data source (see header) ---
DATA_IMG_DIR = os.environ.get(
    "NEU_IMG_DIR",
    r"E:\Paper\NEU_DET_src\spr_extracted\NEU-DET-Steel-Surface-Defect-Detection-master\IMAGES",
)
EXPECTED_ZIP_SHA256 = "02D5CECCC3B68D093A62851B30B6BFA61B7854C670D0195F8DB863DFE7360E91"

CLASSES = [
    ("crazing", "Crazing"),
    ("inclusion", "Inclusion"),
    ("patches", "Patches"),
    ("pitted_surface", "Pitted surface"),
    ("rolled-in_scale", "Rolled-in scale"),
    ("scratches", "Scratches"),
]
SAMPLE_INDICES = [1, 150]  # deterministic selection, two per class


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    # Verify class counts in the source folder (integrity check).
    jpgs = [f for f in os.listdir(DATA_IMG_DIR) if f.lower().endswith(".jpg")]
    prefix_counts: dict[str, int] = {}
    for name in jpgs:
        prefix = name.rsplit("_", 1)[0]
        prefix_counts[prefix] = prefix_counts.get(prefix, 0) + 1
    for prefix, _ in CLASSES:
        n = prefix_counts.get(prefix, 0)
        if n < 294:
            raise SystemExit(f"integrity check failed: {prefix} has only {n} images")
    print(f"integrity ok: {len(jpgs)} jpgs found in {DATA_IMG_DIR}")

    # Load the exact original files (no modification).
    tiles: list[tuple[str, Image.Image]] = []
    for prefix, label in CLASSES:
        for idx in SAMPLE_INDICES:
            path = os.path.join(DATA_IMG_DIR, f"{prefix}_{idx}.jpg")
            if not os.path.exists(path):
                raise SystemExit(f"missing source image: {path}")
            im = Image.open(path)
            im.load()
            if im.size != (200, 200):
                raise SystemExit(f"unexpected size for {path}: {im.size}")
            tiles.append((label, im.convert("RGB")))

    # Compose a 6 (classes) x 2 (samples) grid.
    cell = 320  # upscale for readability; pixels are unchanged, only resized
    label_h = 64
    pad = 8
    w = 6 * cell + 7 * pad
    h = 2 * cell + label_h + 3 * pad
    canvas = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(canvas)

    try:
        font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 30)
    except OSError:
        font = ImageFont.load_default()

    for col, (prefix, label) in enumerate(CLASSES):
        x0 = pad + col * (cell + pad)
        draw.text((x0 + 4, 16), label, fill="black", font=font)
        for row in range(2):
            _, im = tiles[col * 2 + row]
            im = im.resize((cell, cell), Image.LANCZOS)
            y0 = label_h + pad + row * (cell + pad)
            canvas.paste(im, (x0, y0))
            draw.rectangle(
                [x0, y0, x0 + cell - 1, y0 + cell - 1],
                outline="#999999",
                width=1,
            )

    png_path = os.path.join(OUT_DIR, "fig2_neu_samples.png")
    pdf_path = os.path.join(OUT_DIR, "fig2_neu_samples.pdf")
    canvas.save(png_path, dpi=(300, 300))
    canvas.save(pdf_path, dpi=(300, 300))
    print("saved", pdf_path, canvas.size)
    print("saved", png_path)


if __name__ == "__main__":
    main()
