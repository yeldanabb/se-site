# Prompts prepared for bolt.new but NOT run there

The free bolt.new token limit was reached after the first prompt (see `01_bolt_master_prompt.md`). These follow-up prompts had been prepared. Their work was done instead in the Claude session recorded in `03_review_findings.md`. They are kept here so the planned workflow is documented. Do not present them as bolt.new exchanges.

## Prompt 2 – i18n and structure
```text
Review the site against these rules and fix only what is wrong, editing the smallest number of files:
1. en.json, ru.json and kk.json must have identical keys; list any mismatch and fix it.
2. No visible text may be hard-coded outside the JSON files except English fallback.
3. Switching language must keep me on the same page, update document.title, meta description and <html lang>, and every internal link must keep ?lang=.
4. The language selector must be visible on every page including 404.html and on mobile.
5. Check Kazakh letters render correctly in the fonts.
Do not redesign anything. Show a short list of files you changed.
```

## Prompt 3 – mobile, accessibility, polish
```text
Improve only css/styles.css, js/nav.js and js/reveal.js, plus HTML attributes where needed:
1. At 360 px width no page may scroll horizontally; fix any overflow.
2. The hamburger menu must work with keyboard (Enter, Escape) and set aria-expanded.
3. Add a visible focus outline, a skip-to-content link and correct aria-current on the active page.
4. Ensure text contrast meets WCAG AA in both light and dark themes.
5. Make reveal-on-scroll, card hover/tilt and hero animation smooth, and disable them under prefers-reduced-motion.
6. Keep the two-line dombra-string divider motif consistent on all pages.
Do not change content or translations.
```

## Prompt 4 – robustness and cleanup
```text
Perform a cleanup pass without changing the design:
1. If a translation key, JSON file or image is missing, the page must still work (fallback to English, placeholder image).
2. Make 404.html show the active language and a link home; check .htaccess has ErrorDocument 404 /404.html.
3. Remove unused CSS, JavaScript, files and packages; remove any placeholder or invented text, and any secret or key.
4. Add alt text keys for all images and rel="noopener noreferrer" for external links opening in a new tab.
5. Update README.md and AGENTS.md to match the final structure.
List every file you changed and why.
```

## Prompt 5 (optional) – French
```text
Add French as a fourth language: create locales/fr.json with exactly the same keys as en.json, add an FR button to the language selector on every page, and make fr work in i18n.js (URL parameter, localStorage, html lang=fr). Do not change any other content or design.
```
Not implemented. The site is ready for it (see README, "Adding a fourth language").
