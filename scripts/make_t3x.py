"""Turn a PNG (up to 48x48) into a one-image .t3x sprite sheet for Universal-Updater.

  python scripts/make_t3x.py unistore/icon.png unistore/tfh-2player-coop-ips.t3x   (needs Pillow)

Follows the layout written by devkitPro's tex3ds (atlas, rgba8888, no border, no compression).
"""
import struct, sys
from PIL import Image


def pot(n):
    p = 8
    while p < n:
        p *= 2
    return p


def morton(i):
    """(x, y) inside an 8x8 tile for the i-th stored pixel."""
    return (i & 1) | (i >> 1 & 2) | (i >> 2 & 4), (i >> 1 & 1) | (i >> 2 & 2) | (i >> 3 & 4)


def build(image):
    image = image.convert("RGBA")
    w, h = image.size
    if w > 48 or h > 48:
        sys.exit("Universal-Updater icons must be 48x48 or smaller")
    tw, th = pot(w), pot(h)
    canvas = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    canvas.paste(image, (0, 0))
    px = canvas.load()
    data = bytearray()
    for ty in range(0, th, 8):
        for tx in range(0, tw, 8):
            for i in range(64):
                x, y = morton(i)
                r, g, b, a = px[tx + x, ty + y]
                data += bytes((a, b, g, r))
    params = (tw.bit_length() - 4) | (th.bit_length() - 4) << 3     # 2D texture
    out = struct.pack("<HBBB", 1, params, 0, 0)                     # 1 sprite, RGBA8, no mipmaps
    # width, height, then left/top/right/bottom in 1/1024 units; v counts up from the bottom
    out += struct.pack("<6H", w, h, 0, 1024, w * 1024 // tw, 1024 - h * 1024 // th)
    out += struct.pack("<I", len(data) << 8)                        # type 0 (stored), 24-bit size
    return out + bytes(data)


if __name__ == "__main__":
    blob = build(Image.open(sys.argv[1]))
    open(sys.argv[2], "wb").write(blob)
    print(f"wrote {sys.argv[2]}: {len(blob)} bytes")
