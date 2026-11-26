# Regenerating the profile assets

Everything in `assets/` is generated, nothing is hand-drawn in an editor.

| Step | Command | Output |
|------|---------|--------|
| 1. Render brain frames (headless Chrome/Edge, `brain.html`) | `python tools/render_frames.py 80` | `tools/_frames/*.png` |
| 2. Assemble the hero (needs Pillow) | `python tools/build_hero.py` | `assets/hero.gif`, `assets/hero.png` |
| 3. Vector assets (wordmark, network, cards, icons, figures) | `python tools/gen_svgs.py` | `assets/*.svg` |
| 4. Imaging illustrations (needs Pillow + numpy) | `python tools/gen_art.py` | `assets/projects/histopathology.svg`, `retina.svg` |
| 5. Local preview (needs `gh` login) | `python tools/preview.py` | `preview-dark.html`, `preview-light.html` |

The brain animation is a seamless 10 s loop (80 frames, every animated value uses an integer frequency).
Figures are original illustrations: they are not patient data, dataset images or real brand logos.

Logos in `tools/logos/` come from [simple-icons](https://github.com/simple-icons/simple-icons) (CC0 data). Python, PyTorch, TensorFlow and OpenCV marks belong to their owners and are used only to indicate the tools.
