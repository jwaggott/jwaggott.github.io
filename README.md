# John Waggott’s portfolio

Live: https://jwaggott.github.io/

The portfolio has one editable source: `index.html`. Its HTML, styles and navigation are together in that file. Images and the one-page PDF are normal static assets. Clean URL folder copies are generated from the same HTML for GitHub Pages; legacy `.html` links still work. The generator and checks are available as `scripts/publish-single-html.py` and `tests/single_html.py` on the maintenance branch. Run the generator from the portfolio root, or set `PORTFOLIO_ROOT` to its path.

The older Python résumé builder, LaTeX template, tests and publishing helpers remain available on the `archive/portfolio-build-tools` branch. The résumé preview is rendered from the downloadable PDF and includes its extracted text for accessibility.

`front-office/` is a generated game release whose source lives at https://github.com/jwaggott/front-office . It is marked generated in GitHub language detection; it is not part of the portfolio’s handwritten source. Its release provenance is in `front-office/RELEASE.json`.

Owner-provided photos are used for personal imagery. The wilderness image uses an image-tool crop from an owner-supplied canoe photograph. The favicon and school event image use the wider lectern-photo edit previewed and approved by the owner. The older RSGC crest was supplied by the owner and processed for transparency. These edited assets are not guaranteed pixel-identical to the originals. Existing app covers and the lakeshore painting are AI-assisted artwork previously approved by the owner. The site’s copy, layout and content are directed by John Waggott; Codex assists with implementation and verification.
