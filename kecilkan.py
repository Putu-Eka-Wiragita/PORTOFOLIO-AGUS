from pathlib import Path
from PIL import Image

for p in Path("assets").glob("poster-*.png"):
    img = Image.open(p)
    if img.width > 1600:
        h = round(img.height * 1600 / img.width)
        img = img.resize((1600, h), Image.LANCZOS)
    img.save(p, optimize=True)
    print(p.name, round(p.stat().st_size / 1_048_576, 1), "MB")