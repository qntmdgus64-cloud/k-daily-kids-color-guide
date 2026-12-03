# K-Daily Kids — Color Reference

Full-color reference pictures for the 24 scenes of *K-Daily Kids: Our First Year in Seoul*
(children ages 6–10), the coloring book by Brother Books.

- `index.html` — the reference page, one figure per scene, grouped by season
- `scenes.json` — scene number, title, season, story, quiz, answer, coloring mission
- `img/01.webp` … `img/24.webp` — color versions of the printed line drawings
- `build_site.py` in the workspace rebuilds `index.html` and `scenes.json` from `work/kdaily-kids/scenes.py`

The page is marked `noindex, nofollow` and `robots.txt` disallows crawlers: it is reachable
only through the QR code printed inside the book (page 3).

The QR code in the book points to https://qntmdgus64-cloud.github.io/k-daily-kids-color-guide/
