# John Waggott — personal website

A static portfolio for professional contacts, built with HTML, CSS and a small optional JavaScript enhancement. Live at https://jwaggott.github.io/.

Projects, experience and contact information are present in HTML and work without JavaScript. Native anchor navigation supports direct links. Short transitions respect reduced-motion preferences. No accounts, tracking libraries or build dependencies are used.

## Run and verify

```
python -m http.server 3000 --bind 0.0.0.0
node --check site.js
python tests/portfolio.py
```

The browser checks require Python Playwright and Chromium. They cover phone and desktop layouts, keyboard navigation, direct section links, scripts-disabled access, images and reduced motion.

GitHub Pages publishes from main. See docs/WEBSITE-AUDIT.md for the observed problems and remediation. Original base-camp artwork is retained in assets. The Boreal Bound image is a screenshot of the working app with example inputs; the Front Office screenshot was refreshed from the public landing page.

Created and directed by John Waggott. AI assistance from Codex supported the audit, copy editing, implementation and verification. Project descriptions distinguish product direction from AI-assisted development. Participation figures and employment dates are owner-supplied; no usage metrics or professional qualifications are inferred.
