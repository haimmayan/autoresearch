"""Generate the Compounder app icon as a macOS .icns — pure standard library.

No PIL, no cairo, no external rasterizer. We render the icon parametrically at each
size needed for a Retina .icns and pack the PNGs into the .icns container by hand.
Design: a rounded-square emerald gradient (the "money/compounding" cue) with an
ascending bar chart, the tallest bar in gold — the outperforming compounder.

Run:  python3 investing/app/make_icon.py
Writes: Compounder.app/Contents/Resources/AppIcon.icns  and  investing/app/icon-1024.png
"""

from __future__ import annotations

import os
import struct
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ICNS_OUT = os.path.join(HERE, "Compounder.app", "Contents", "Resources", "AppIcon.icns")
PNG_OUT = os.path.join(HERE, "icon-1024.png")


def _lerp(a, b, t):
    return a + (b - a) * t


def _clamp8(x):
    return 0 if x < 0 else (255 if x > 255 else int(x))


def render(size: int) -> bytes:
    """Return raw RGBA bytes (size*size*4) for the icon at the given pixel size."""
    s = float(size)
    radius = 0.2235 * s  # macOS squircle-ish corner radius

    # palette
    top = (11, 94, 62)      # deep green
    bot = (16, 185, 129)    # emerald
    white = (244, 247, 245)
    gold = (242, 193, 78)

    # bar layout (normalized 0..1)
    x0, x1 = 0.17, 0.83
    n = 5
    region = x1 - x0
    barw = region / (n + (n - 1) * 0.55)
    gap = 0.55 * barw
    base_v = 0.805
    chart_top = 0.20
    chart_h = base_v - chart_top
    fracs = [0.28, 0.44, 0.60, 0.75, 0.94]

    bars = []
    for i in range(n):
        left = x0 + i * (barw + gap)
        right = left + barw
        top_v = base_v - fracs[i] * chart_h
        col = gold if i == n - 1 else white
        bars.append((left, right, top_v, col))

    def corner_alpha(px, py):
        # anti-aliased rounded-rect coverage at pixel center
        cx = min(px, s - px)
        cy = min(py, s - py)
        # only corners curve
        dx = radius - cx
        dy = radius - cy
        if dx <= 0 or dy <= 0:
            return 1.0
        dist = (dx * dx + dy * dy) ** 0.5
        cov = radius - dist + 0.5  # 1px feather
        if cov <= 0:
            return 0.0
        if cov >= 1:
            return 1.0
        return cov

    out = bytearray(size * size * 4)
    idx = 0
    for y in range(size):
        py = y + 0.5
        v = py / s
        # background gradient for this row
        bg = (
            _lerp(top[0], bot[0], v),
            _lerp(top[1], bot[1], v),
            _lerp(top[2], bot[2], v),
        )
        for x in range(size):
            px = x + 0.5
            u = px / s
            r, g, b = bg

            # baseline
            if base_v - 0.006 <= v <= base_v + 0.006 and 0.15 <= u <= 0.85:
                r = _lerp(r, 255, 0.45)
                g = _lerp(g, 255, 0.45)
                b = _lerp(b, 255, 0.45)

            # bars (opaque, drawn over bg)
            for left, right, top_v, col in bars:
                if left <= u <= right and top_v <= v <= base_v:
                    r, g, b = col
                    break

            a = corner_alpha(px, py) * 255.0
            out[idx] = _clamp8(r)
            out[idx + 1] = _clamp8(g)
            out[idx + 2] = _clamp8(b)
            out[idx + 3] = _clamp8(a)
            idx += 4
    return bytes(out)


def png_encode(size: int, rgba: bytes) -> bytes:
    stride = size * 4
    raw = bytearray()
    for y in range(size):
        raw.append(0)  # filter type 0 (none)
        raw += rgba[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(typ: bytes, data: bytes) -> bytes:
        body = typ + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)  # 8-bit RGBA
    return sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", comp) + chunk(b"IEND", b"")


def build_icns(png_by_size: dict) -> bytes:
    # OSType -> source size (PNG-based entries read by modern macOS)
    types = [
        (b"icp4", 16),
        (b"icp5", 32),
        (b"icp6", 64),
        (b"ic07", 128),
        (b"ic08", 256),
        (b"ic09", 512),
        (b"ic10", 1024),
        (b"ic11", 32),   # 16@2x
        (b"ic12", 64),   # 32@2x
        (b"ic13", 256),  # 128@2x
        (b"ic14", 512),  # 256@2x
    ]
    entries = bytearray()
    for ostype, sz in types:
        data = png_by_size[sz]
        entries += ostype + struct.pack(">I", len(data) + 8) + data
    total = 8 + len(entries)
    return b"icns" + struct.pack(">I", total) + bytes(entries)


def main():
    sizes = [16, 32, 64, 128, 256, 512, 1024]
    png_by_size = {}
    for sz in sizes:
        png_by_size[sz] = png_encode(sz, render(sz))

    os.makedirs(os.path.dirname(ICNS_OUT), exist_ok=True)
    with open(ICNS_OUT, "wb") as f:
        f.write(build_icns(png_by_size))
    with open(PNG_OUT, "wb") as f:
        f.write(png_by_size[1024])
    print(f"wrote {ICNS_OUT} ({os.path.getsize(ICNS_OUT)} bytes)")
    print(f"wrote {PNG_OUT} ({os.path.getsize(PNG_OUT)} bytes)")


if __name__ == "__main__":
    main()
