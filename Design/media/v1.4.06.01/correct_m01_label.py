"""Relocate the M01c resultant label in the exact v1.4.06 donor GIF.

No original layered generator was retained. Use the pinned donor GIF as
reconstruction input; leave every pixel outside the two label patches intact.
The old label's obscured shaft is reconstructed from a parallel sample of
the same shaft. Redraw only the label with the original fade and motion.
"""
import argparse
import hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASELINE = "4ed8a64b112334f8c8e41e92e5b8207019297dd4"
INK = np.array([105, 62, 150], dtype=float)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf"

def git_hash(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def label_mask():
    scale = 4
    img = Image.new("L", (50*scale, 30*scale))
    d = ImageDraw.Draw(img)
    d.text((0, 0), "F", font=ImageFont.truetype(FONT, 24*scale), fill=255, anchor="lt")
    d.text((15*scale, 10*scale), "tot", font=ImageFont.truetype(FONT, 16*scale), fill=255, anchor="lt")
    # Limit new alpha levels so RGB colors can be encoded exactly in GIF.
    return np.round(np.asarray(img.resize((50, 30), Image.Resampling.LANCZOS))/17)*17

def palette_exact(rgb):
    pixels = rgb.reshape(-1, 3)
    colors, idx = np.unique(pixels, axis=0, return_inverse=True)
    if len(colors) > 256:
        raise RuntimeError(f"Frame requires {len(colors)} colors")
    im = Image.fromarray(idx.reshape(rgb.shape[:2]).astype('uint8'), mode="P")
    im.putpalette(np.pad(colors, ((0, 256-len(colors)),(0, 0))).flatten().tolist())
    return im

def run(src, dst):
    assert git_hash(src.read_bytes()) == BASELINE, "Wrong donor bytes"
    with Image.open(src) as im:
        assert (im.size, im.n_frames, im.info["loop"]) == ((1100,620),45,0)
        frames, durations = [], []
        for i in range(im.n_frames):
            im.seek(i)
            frames.append(np.array(im.convert("RGB")))
            durations.append(im.info["duration"])
    static = frames[0].astype(float)
    glyph = label_mask()/255
    outputs, patches = [], []
    for i, original in enumerate(frames):
        f = original.copy()
        allowed = np.zeros(f.shape[:2], dtype=bool)
        if i >= 11:
            if i < 22:
                dx = dy = 0
            else:
                # Track the moving shaft, rather than estimate motion.
                m = (f[:,:,0] == 105) & (f[:,:,1] == 62) & (f[:,:,2] >= 149) & (f[:,:,2] <= 150)
                ys, xs = np.where(m)
                dx, dy = int(xs.min())-537, int(ys.min())-200
            y0,y1,x0,x1 = 264+dy, 291+dy, 605+dx, 655+dx
            # At x+60, y-44 the original shaft has the same raster phase.
            # For the right side of the patch x+30, y-22 avoids the tip.
            # The slope is -11/15 in image coordinates.
            for y in range(y0,y1):
                for x in range(x0,x1):
                    shift = 60 if x < 625+dx else 30
                    xx, yy = x+shift, y-shift*11//15
                    ref = original[yy,xx].astype(float)
                    ref_bg = static[yy,xx]
                    bg = static[y,x]
                    # Estimate alpha from the untouched shaft's color.
                    diff = INK - ref_bg
                    alpha = np.clip(np.dot(ref-ref_bg,diff)/np.dot(diff,diff),0,1)
                    if alpha < .025:
                        # Only restore pixels altered by purple ink;
                        # avoid touching unrelated quantization noise.
                        old = original[y,x].astype(float)
                        old_alpha = np.dot(old-bg,INK-bg)/np.dot(INK-bg,INK-bg)
                        if old_alpha > .022:
                            f[y,x] = bg.astype('uint8')
                            allowed[y,x] = True
                    else:
                        estimated = np.rint(bg + alpha*(INK-bg)).astype('uint8')
                        old = original[y,x].astype(float)
                        # The label can increase shaft opacity during fade-in.
                        # Keep the original shaft pixel otherwise.
                        old_alpha = np.dot(old-bg,INK-bg)/np.dot(INK-bg,INK-bg)
                        if old_alpha > alpha + .045:
                            f[y,x] = estimated
                            allowed[y,x] = True
            # Match opacity to the original arrow's fill color.
            sample = original[232+dy,680+dx].astype(float)
            bg = static[232+dy,680+dx]
            alpha = np.clip(np.dot(sample-bg,INK-bg)/np.dot(INK-bg,INK-bg),0,1)
            if i >= 19:
                alpha = 1.0
            gx,gy = 585+dx, 236+dy
            patch = f[gy:gy+30,gx:gx+50].astype(float)
            mask = glyph > 0
            patch[mask] = np.rint(patch[mask] + (alpha*glyph[mask,None])*(INK-patch[mask]))
            f[gy:gy+30,gx:gx+50] = patch.astype('uint8')
            allowed[gy:gy+30,gx:gx+50] |= mask
        assert np.array_equal(f[~allowed], original[~allowed])
        outputs.append(f)
        patches.append(allowed)
    indexed = [palette_exact(f) for f in outputs]
    indexed[0].save(dst, save_all=True, append_images=indexed[1:], duration=durations,
                    loop=0, disposal=2, optimize=False, include_color_table=True)
    with Image.open(dst) as im:
        assert (im.size,im.n_frames,im.info["loop"]) == ((1100,620),45,0)
        for i, expected in enumerate(outputs):
            im.seek(i)
            assert im.info["duration"] == durations[i], (i, "timing")
            actual = np.array(im.convert("RGB"))
            assert np.array_equal(actual,expected), (i,"encoding changed pixels")
            assert np.array_equal(actual[~patches[i]],frames[i][~patches[i]]), (i,"outside patch")
    print("45 frames, all timings, dimensions, looping and unedited pixels verified")
    print("Original SHA256:",hashlib.sha256(src.read_bytes()).hexdigest())
    print("Corrected SHA256:",hashlib.sha256(dst.read_bytes()).hexdigest())

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("output",type=Path)
    a = p.parse_args()
    run(a.input,a.output)
