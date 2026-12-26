"""Derive episode assets from source data. Bounds are west, south, east, north."""

import gzip
from pathlib import Path

import numpy as np
import rasterio as rio
import shapefile
from PIL import Image
from rasterio.features import rasterize
from rasterio.transform import from_bounds
from rasterio.windows import Window
from scipy.ndimage import gaussian_filter, maximum_filter


def marble(bounds):
    west, south, east, north = bounds
    x0, y0, x1, y1 = [
        round(i * 240) for i in (west + 180, 90 - north, east + 180, 90 - south)
    ]
    rgb = np.empty((y1 - y0, x1 - x0, 3), dtype=np.uint8)
    for col in range(x0 // 21600, (x1 - 1) // 21600 + 1):
        for row in range(y0 // 21600, (y1 - 1) // 21600 + 1):
            x, y = col * 21600, row * 21600
            l, t, r, b = max(x0, x), max(y0, y), min(x1, x + 21600), min(y1, y + 21600)
            with rio.open(
                next(
                    Path("maps/blue-marble").glob(
                        "*." + "ABCD"[col] + str(row + 1) + ".jpg"
                    )
                )
            ) as src:
                part = src.read(window=Window(l - x, t - y, r - l, b - t))
                rgb[t - y0 : b - y0, l - x0 : r - x0] = part.transpose(1, 2, 0)
    return rgb


def archipelago():
    bounds = (103, -18.4, 119, 3.6)
    rgb = marble(bounds)
    h, w, _ = rgb.shape
    with shapefile.Reader("maps/natural-earth/ne_10m_land.zip") as land:
        mask = rasterize(
            ((s.__geo_interface__, 1) for s in land.iterShapes(bbox=bounds)),
            out_shape=(h, w),
            transform=from_bounds(*bounds, w, h),
            dtype="uint8",
        )
    coast = maximum_filter(mask, size=6) - mask
    halo = gaussian_filter(mask.astype("f"), 12)
    for i, a in enumerate(rgb.transpose(2, 0, 1)):
        water = np.clip(
            (a.astype("f") - [0, 12, 38][i]) * [0.48, 0.89, 0.90][i]
            + [6, 31, 53][i]
            + halo * [45, 107, 115][i]
            + coast * [96, 100, 81][i],
            0,
            255,
        )
        a[:] = np.where(
            mask, np.clip(a * [1.22, 1.29, 1.08][i] + [17, 19, 12][i], 0, 255), water
        )
    Image.fromarray(rgb).save("media/java-bali.jpg", quality=95, subsampling=0)


def detail():
    scene = next(Path("maps/sentinel-2").glob("*.json"))
    import json

    m = json.loads(scene.read_text())
    channels = []
    for name in ["red", "green", "blue"]:
        band = m["assets"][name]
        with rio.open(
            scene.with_name(scene.stem + "-" + band["href"].split("/")[-1])
        ) as src:
            a = src.read(1, window=Window(6656, 3950, 4096, 4096))
            p = band["raster:bands"][0]
            offset = (
                0
                if m["properties"].get("earthsearch:boa_offset_applied")
                else p.get("offset", 0)
            )
            channels.append(
                (np.clip((a * p["scale"] + offset) / 0.245, 0, 1) ** 0.55 * 255).astype(
                    "uint8"
                )
            )
    Image.fromarray(np.stack(channels, axis=-1)).save(
        "maps/sentinel-2/bali-4096.jpg", quality=95
    )
    with rio.open("maps/open-aerial-map/nusa-penida.tif") as src:
        print("OAM", src.shape, src.count, src.dtypes)
        thumb = src.read(
            [1, 2, 3], out_shape=(3, round(src.height * 4096 / src.width), 4096)
        ).transpose(1, 2, 0)
        alpha = src.dataset_mask(out_shape=thumb.shape[:2])
        Image.fromarray(np.dstack([thumb, alpha])).save(
            "maps/open-aerial-map/nusa-penida.png"
        )
    with gzip.open("maps/elevation/S09E115.hgt.gz", "rb") as f:
        z = np.frombuffer(f.read(), dtype=">i2").reshape(3601, 3601).astype("f")
    z[z < -1000] = 0
    y, x = np.gradient(z, 30)
    shade = (0.65 - x * 0.53 + y * 0.53) / np.sqrt(1 + x * x + y * y)
    Image.fromarray(np.clip(shade * 230 + 20, 0, 255).astype("uint8")).save(
        "maps/elevation/bali-hillshade.png"
    )


if __name__ == "__main__":
    import sys

    if "detail" in sys.argv:
        detail()
    else:
        archipelago()
