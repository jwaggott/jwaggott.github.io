# John Waggott — illustrated portfolio

A static, four-page portfolio at https://jwaggott.github.io/.

- About Me: a short introduction against painted Canadian lakeshore artwork.
- Experience: one scrollable record of work, leadership, education, qualifications and awards.
- Projects: visual cards for Boreal Bound and Front Office, short descriptions, app and source links, and the intramural league.
- Connect: email, LinkedIn, GitHub and résumé links.
- Résumé: a position-neutral digital view and downloadable one-page PDF.

Every page uses real HTML links and works without JavaScript. Native page URLs support sharing and Back navigation. The small optional script preserves old single-page hash links and adds a brief reduced-motion-aware entrance fade. Text and controls are HTML, not embedded in the illustration.

## Run and check

```
python -m http.server 3000 --bind 0.0.0.0
node --check site.js
python tests/portfolio.py
```

Browser checks require Python Playwright and Chromium. They cover all four pages at 320px, 390px, 768px and 1440px, active navigation, browser history, old links, experience section navigation, image loading, keyboard access, reduced motion and scripts-disabled navigation.

GitHub Pages publishes the main branch. No framework, build step, tracking library or account system is required. Shared header markup is present in each HTML page and should be updated together.

## Artwork and attribution

The lakeshore illustration is AI-generated artwork derived from the owner-approved rendering. Experience uses an editorial layout grouped by employer, with a small AI-generated lakeshore vignette and source-attributed official club logos. The project covers are original, owner-approved illustrations in each app’s visual style. Original base-camp assets remain in the repository.

Created and directed by John Waggott. Codex assisted with implementation, copy, testing and artwork. The approved layout restores the outdoors illustration and separates content into pages after the owner rejected the text-heavy audit revision. See docs/WEBSITE-AUDIT.md for that history. Experience dates and participation figures are owner-supplied; no usage statistics or qualifications are inferred.

## Résumé

Public résumé content comes from the owner-uploaded camp résumé and subsequent corrections, including the October 2026 front-desk end date. The public copy uses professional links and email; the uploaded private telephone number is omitted. Expired safety certifications remain explicitly expired. Edit resume/content.json and run python scripts/build-resume.py (requires pdfLaTeX) to rebuild the PDF and its exact PDF-rendered preview (also requires Poppler and Pillow). The Jake’s Resume-inspired layout attribution and MIT license are in resume/TEMPLATE-LICENSE.txt.

## Front Office public hosting

The `/front-office/` directory is a built release of [jwaggott/front-office](https://github.com/jwaggott/front-office), not a second source copy to edit. `front-office/RELEASE.json` records its exact source commit. To publish an update, commit the source repository and run `python scripts/sync-front-office.py --source /path/to/front-office`. Commit the generated release with the portfolio update.

This static edition uses bundled dated evidence and local feedback downloads. Careers can be exported from the former host and restored on the GitHub Pages origin. No server or private review database is included in the release.


Public pages use `/experience/`, `/projects/`, `/connect/` and `/resume/`. Edit the root HTML files and run `python scripts/build-pages.py` to sync the folder pages. The résumé builder also runs this step. Original `.html` URLs remain functional and normalise to clean URLs in the browser.
