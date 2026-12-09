# vilkio.com

Static site: English at `/`, Lithuanian at `/lt/`. Deploy this folder as-is (no build step).

- Page text and layout: `_src/build.py`. Run `OUT=website python3 website/_src/build.py` from the repo root to regenerate both `index.html` files.
- `style.css` and `main.js` (wiring diagram drawn at real pixel size, pilot form) are copied from `_src/`.
- Fonts self-hosted (OFL): Space Grotesk, Inter, IBM Plex Mono. Logo from the Vilkio kit.
- The pilot form opens the visitor's email app to hello@vilkio.com (no backend).
