"""Assemble hero.gif (+ hero.png fallback, hero.webp) from tools/_frames/*.png."""
import glob, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
files = sorted(glob.glob(os.path.join(HERE, "_frames", "f*.png")))
WIDTH = 840
frames = [Image.open(f).convert("RGB") for f in files]
frames = [f.resize((WIDTH, round(f.height * WIDTH / f.width)), Image.LANCZOS) for f in frames]
# one shared palette from sampled frames keeps size small and colours stable
sheet = Image.new("RGB", (frames[0].width, frames[0].height * 5))
for i, k in enumerate(range(0, len(frames), max(1, len(frames) // 5))[:5]):
    sheet.paste(frames[k], (0, i * frames[0].height))
pal = sheet.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
out = os.path.join(ROOT, "assets"); os.makedirs(out, exist_ok=True)
q[0].save(os.path.join(out, "hero.gif"), save_all=True, append_images=q[1:], duration=125, loop=0, optimize=True, disposal=1)
frames[30 % len(frames)].save(os.path.join(out, "hero.png"), optimize=True)
for n in ("hero.gif", "hero.png"):
    print(n, round(os.path.getsize(os.path.join(out, n)) / 1024), "KB")
