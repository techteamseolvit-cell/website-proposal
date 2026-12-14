"""Make the white backdrop of a client logo transparent (flood from the borders) and crop to the artwork."""
import sys
import numpy as np
from PIL import Image, ImageFilter


def clean(src, dst, trim=0, thr=215, maxw=1200):
    im = Image.open(src).convert("RGBA")
    if trim:
        im = im.crop((trim, trim, im.size[0] - trim, im.size[1] - trim))
    a = np.array(im).astype(int)
    mn, mx = a[..., :3].min(2), a[..., :3].max(2)
    cand = (mn > thr) & ((mx - mn) < 30)
    h, w = cand.shape
    flat = bytearray(cand.astype("uint8").tobytes())
    bg = bytearray(h * w)
    stack = [i for i in list(range(w)) + list(range((h - 1) * w, h * w)) + list(range(0, h * w, w)) + list(range(w - 1, h * w, w)) if flat[i]]
    for i in stack:
        bg[i] = 1
    while stack:
        i = stack.pop()
        x = i % w
        for j in (i - w, i + w, i - 1 if x else -1, i + 1 if x < w - 1 else -1):
            if 0 <= j < h * w and flat[j] and not bg[j]:
                bg[j] = 1
                stack.append(j)
    bgm = np.frombuffer(bytes(bg), dtype="uint8").reshape(h, w) > 0
    grow = np.array(Image.fromarray(bgm.astype("uint8") * 255).filter(ImageFilter.MaxFilter(5))) > 0
    fringe = grow & ~bgm & (mn > 170) & ((mx - mn) < 60)
    out = np.array(im)
    out[bgm | fringe, 3] = 0
    r = Image.fromarray(out.astype("uint8"), "RGBA")
    r = r.crop(r.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox())
    r.thumbnail((maxw, maxw), Image.LANCZOS)
    r.save(dst)
    return r.size


if __name__ == "__main__":
    print(clean(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 0))
