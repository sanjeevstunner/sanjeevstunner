"""Compose the 26 README tiles (light/dark square x blank + 12 pieces) for one board + piece set.

Usage: python scripts/gen_tiles.py <boards-and-pieces-repo> <board> <pieces> <out-dir>
"""
import sys
from pathlib import Path
from PIL import Image

src, board, pieces, out = Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4])
SIZE = 60
img = Image.open(next((src / "boards").glob(f"{board}.*"))).convert("RGBA")
sq = img.width // 8
# a8 is light, b8 is dark
tiles = {
    "l": img.crop((0, 0, sq, sq)).resize((SIZE, SIZE), Image.LANCZOS),
    "d": img.crop((sq, 0, 2 * sq, sq)).resize((SIZE, SIZE), Image.LANCZOS),
}
out.mkdir(parents=True, exist_ok=True)
for c, tile in tiles.items():
    tile.save(out / f"{c}-blank.png", optimize=True)
    for p in (a + b for a in "wb" for b in "kqrbnp"):
        pc = Image.open(src / "pieces" / pieces / f"{p}.png").convert("RGBA").resize((SIZE, SIZE), Image.LANCZOS)
        t = tile.copy()
        t.alpha_composite(pc)
        t.save(out / f"{c}-{p}.png", optimize=True)
