# Portfolio audit and remediation

Purpose: assess the site as a professional introduction for employers. Baseline: commit 0933788. This is a source and Chromium review, not audience research or a full accessibility certification.

## Verdict

The old site prioritises proving it can animate a canoe over proving why someone should speak to its owner. The outdoor identity is memorable; the mandatory game interface makes the work harder to assess. The right fix is to preserve the identity and remove the admission process.

## Findings, in priority order

1. **The first impression is a blocked page.** A first-time visitor is forced into a lengthy parchment introduction. They cannot scan projects or experience until they dismiss it. Remove the automatic introduction and put a concise introduction on the page.
2. **The strongest new project is absent.** Boreal Bound has a live app and a repository but no portfolio entry. Show both apps with screenshots, specific descriptions and direct live/source links.
3. **The copy asks for credibility instead of demonstrating it.** “The next household name” and “push boundaries in everything I do” make large claims without evidence. Replace with concrete work, responsibilities and honest project boundaries.
4. **Navigation is intentionally slow.** A dock journey takes 1.4 seconds before additional timed cloud transitions. An employer opening three sections should not have to play through three transitions. Use real anchor links, browser history and immediate access.
5. **Mobile is a cropped desktop game.** At a tested 390px width, the map stays 850px wide and needs horizontal panning. Replace with a responsive content layout.
6. **The notebook is an awkward reading container.** Fixed-size dialogs and separately scrollable book pages make longer experience content hard to scan. Use ordinary document sections and one page scroll.
7. **The work is described too vaguely.** “Combines my passions” does not explain the problem, the implementation or the owner's decisions. Include what each app does, product direction, AI-assisted implementation and current limitations. Do not imply full NFL financial realism.
8. **Important content requires JavaScript.** The baseline initial DOM has no Front Office or Boreal Bound link; project HTML exists in a script string. Render the professional content in HTML so links and experience remain usable with scripts unavailable.
9. **Presentation metadata is weak.** The page lacks a canonical URL and social preview metadata. Add a specific title, description, favicon and a genuine project screenshot as the share image.
10. **The implementation has accumulated conflicting styles.** camp.css repeatedly overrides the same selectors; layout and animation logic share one large HTML script. Replace the layers with a small responsive stylesheet and an optional enhancement script.

## Chosen changes

Use an editorial portfolio in warm paper and pine colours, a canoe mark and project imagery. Lead with a factual introduction; then show software projects, school leadership, work experience, a short personal note and contact. Remove the mandatory intro, cloud delays, game controls and modal books. Retain the original artwork files in the repository. Do not invent outcomes, users, qualifications or performance claims.

Participation figures and work dates were already owner-supplied in the baseline. Retain approximately 70 participants as supplied. Omit the reported 75% increase because the baseline gives no comparison period; do not invent one or claim external verification. Keep existing role dates. Distinguish owner direction from AI-assisted implementation.

## Acceptance checks

- Both apps and their GitHub links are in initial HTML and work without JavaScript.
- Native section links support direct URLs, Back navigation and keyboard access.
- All content fits 320px, 390px, 768px and 1440px viewports without horizontal overflow or nested reading panes.
- One H1, sensible heading order, named navigation, visible focus and a skip link.
- Motion is optional, short, and disabled for reduced-motion preference; no content waits for an animation.
- Images have dimensions and descriptive alternatives; below-fold imagery loads lazily.
- Contact, project screenshots and all external destinations are checked.
- Publish only after browser checks; verify Pages deployment and published assets.

## Verification results

- Chromium checks pass at 320px, 390px, 768px and 1440px: no horizontal overflow, functioning section links, images, keyboard focus and reduced motion.
- Projects and contact navigation work with JavaScript disabled. Native Back navigation was checked.
- axe-core 4.10.3 detected zero WCAG A/AA violations in its automated checks at 390px and 1440px. One check remained incomplete; this is not full accessibility certification.
- Both app destinations returned HTTP 200 with the expected app titles. Front Office screenshot refreshed from its public landing page using verified TLS requests.
- Original artwork and the pre-change implementation remain available in Git history. No saved app journals or careers were modified by this portfolio change.

## Owner-approved visual revision

The owner rejected the first remediation's long, text-heavy presentation. Its functional goals remain useful, but its visual direction did not meet the brief. The next approved rendering restores painted lakeshore artwork and uses a short About Me landing page with separate Experience, Projects, Connect and Other pages. Detailed project information now sits in expandable disclosures. The navigation remains immediate, responsive, keyboard accessible and usable without JavaScript. This is the design now being implemented; the original recommendation for a single scrolling editorial page is superseded.
