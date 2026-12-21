# John Waggott — illustrated portfolio

A static, five-page portfolio at https://jwaggott.github.io/.

- About Me: a short introduction against painted Canadian lakeshore artwork.
- Experience: a concise work history with expandable responsibilities, school leadership and qualifications.
- Projects: visual cards for Boreal Bound and Front Office, short descriptions, app and source links, and the intramural league.
- Connect: email, LinkedIn and GitHub.
- Other: canoe expeditions and sport.

Every page uses real HTML links and works without JavaScript. Native page URLs support sharing and Back navigation. The small optional script preserves old single-page hash links and adds a brief reduced-motion-aware entrance fade. Text and controls are HTML, not embedded in the illustration.

## Run and check

```
python -m http.server 3000 --bind 0.0.0.0
node --check site.js
python tests/portfolio.py
```

Browser checks require Python Playwright and Chromium. They cover all five pages at 320px, 390px, 768px and 1440px, active navigation, browser history, old links, expandable information, image loading, keyboard access, reduced motion and scripts-disabled navigation.

GitHub Pages publishes the main branch. No framework, build step, tracking library or account system is required. Shared header/footer markup is present in each HTML page and should be updated together.

## Artwork and attribution

The lakeshore illustration is AI-generated artwork derived from the owner-approved rendering. The project images are screenshots of the real apps. Original base-camp assets remain in the repository.

Created and directed by John Waggott. Codex assisted with implementation, copy, testing and artwork. The approved layout restores the outdoors illustration and separates content into pages after the owner rejected the text-heavy audit revision. See docs/WEBSITE-AUDIT.md for that history. Experience dates and participation figures are owner-supplied; no usage statistics or qualifications are inferred.
