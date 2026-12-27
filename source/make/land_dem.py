"""Phaistos 3.15 · the land round the palace as a grid of heights, for the pool's far shore (pool.js) (1 December 2026)

Each head's far shore is the real outline of the land seen from the palace of Phaistos: Mount Ida to the north, its western shoulder,
the Messara running east, the Gulf of Messara, the Asterousia to the south. pool.js reads that outline, once for each view, from this
grid: 780 by 640 cells of 100 metres, from 42 km west to 36 km east of the palace's central court and from 42 km north to 22 km south,
each cell's height kept as the square root of its share of 2,600 metres (finer near the sea, where the plain lies), in a grey WebP
without loss (about 89 KB). The sea is 0.

Elevation: Terrain Tiles on the AWS Registry of Open Data (Mapzen/Tilezen), from SRTM (NASA, public domain) among other sources: "Terrain
Tiles: Mapzen/Tilezen and others; SRTM, NASA". The tiles are fetched once into a working folder (night_render.fetch_dem), never into
the app; the app carries only the grid, and fetches nothing while it runs.

    python3 land_dem.py WORKDIR        (writes renders/land/heights.webp)
"""
import math, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import night_render as nr  # noqa: E402  (its tiles, its mosaic, its filters)

RES = 100.0
X0, X1, Z0, Z1 = -42000.0, 36000.0, -42000.0, 22000.0   # metres east (from, to) and south (from the north, to) of the court


def main(work):
    x0, x1, y0, y1 = nr.fetch_dem(work)
    m = nr.mosaic(work, x0, x1, y0, y1)
    kx = 111320.0 * math.cos(math.radians(nr.LAT0))
    ky = 110574.0
    nx, nz = int((X1 - X0) / RES), int((Z1 - Z0) / RES)
    xs = X0 + (np.arange(nx) + 0.5) * RES
    zs = Z0 + (np.arange(nz) + 0.5) * RES
    XX, ZZ = np.meshgrid(xs, zs)
    lon = nr.LON0 + XX / kx
    lat = nr.LAT0 - ZZ / ky
    tx = (lon + 180) / 360 * 2 ** nr.Z
    ty = (1 - np.arcsinh(np.tan(np.radians(lat))) / np.pi) / 2 * 2 ** nr.Z
    r = max(1, int(RES / 31.0 / 2))   # the tiles are about 31 m a cell: a light filter first, to the grid's 100 m
    g = nr.box(nr.box(m, r), r)
    h = nr.bilin(g, (ty - y0) * 256 - 0.5, (tx - x0) * 256 - 0.5).astype(np.float32)
    h = np.where(h <= 0.5, 0.0, np.maximum(h, 1.0))
    v = np.clip(np.round(np.sqrt(h / 2600.0) * 255), 0, 255).astype(np.uint8)
    out = os.path.join(HERE, "renders", "land")
    os.makedirs(out, exist_ok=True)
    Image.fromarray(v, "L").save(os.path.join(out, "heights.webp"), "WEBP", lossless=True, method=6)
    print("heights", nx, "x", nz, "highest", round(float(h.max())), "m")


if __name__ == "__main__":
    main(sys.argv[1])
