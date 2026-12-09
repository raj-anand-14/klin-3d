# Contributing to Kiln 3D

Thanks for helping. Kiln 3D is deliberately one file (`index.html`) with no build step, so anyone can open it and change it.

1. Fork and clone, then run `python3 -m http.server 8000` and open http://localhost:8000.
2. Keep new features inside `index.html`. Load libraries from a pinned CDN version, as three.js is (`three@0.169.0`).
3. Adding to the offline shape library? Add an entry to the `T` object (parts with `shape`, `size`, `position`, `rotation`, `color`) and any synonyms to `alias`.
4. Adding a cloud model? Add it to the `CM` list with its fal.ai endpoint id, input kind (`text` or `image`), price and any default body fields.
5. Never commit API keys. The fal.ai key belongs only in the browser.
6. Open a pull request with a screenshot of what changed.
