# tommy-lambert.github.io

Personal site, bilingual (en-GB at `/`, French at `/fr/`). Visual style inspired by tblflow.com (indigo/cyan palette, light and dark themes, stacked cards, scripted UI scenes) with a Three.js isometric 3D background.

- Content and translations: `tools/build.py` (run `python3 tools/build.py` to regenerate `index.html` and `fr/index.html`).
- 3D scene: `src/scene.js`, bundled to `assets/scene.js` with `esbuild src/scene.js --bundle --minify --format=iife --outfile=assets/scene.js` (needs `npm i three esbuild`).
- Styles and interactions: `assets/site.css`, `assets/site.js`.
