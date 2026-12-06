# Yeldana – Personal Website (TSIS #01)

Trilingual (Kazakh, Russian, English) personal website of a 4th-year Information Systems student at KBTU. Built for the Software Engineering course through a documented vibe-coding workflow: first version generated with bolt.new, then reviewed, fixed and extended with Claude.

**Live site:** https://yeldanabalseit.xo.je/

## Features
- Three languages with a switcher (KK / RU / EN) on every page. The choice stays on the same page, is kept in `?lang=` and remembered in the browser.
- Light and dark theme, no flash on load, follows the system setting on the first visit.
- Responsive from 360 px to 1920 px, mobile menu with keyboard support.
- Pages: Home, Education, Subjects, Interests (hobbies, achievements, languages), Projects and Skills, Plans, Contact and Privacy, 404.
- Accessibility: semantic HTML, skip link, visible focus, aria-current, reduced-motion support, content readable without JavaScript.

## Tech
Plain HTML, CSS and vanilla JavaScript. No framework, no backend, no build step. All visible text lives in `locales/*.json`.

```
index.html education.html subjects.html interests.html projects.html plans.html contact.html 404.html
css/styles.css            styles, design tokens, light and dark themes
js/theme-boot.js          runs in <head>: saved theme, "js" class
js/i18n.js                language detection, JSON loading, text swap, meta, links
js/main.js                shared header and footer, e-mail from parts, buttons, project cards
js/nav.js theme.js reveal.js
locales/en.json ru.json kk.json
assets/img assets/icons
tools/sync_fallback.py    copies English text from en.json into the HTML
tools/check_site.py       static checks (keys, links, alt text, privacy)
docs/                     requirements, design, test evidence
ai-evidence/              AI prompts, responses, evaluation
```

## Run locally
Translations load with `fetch`, so use a local server:

```
python3 -m http.server 8000
```

Open http://localhost:8000

## Checks
```
python3 tools/check_site.py        # must print ALL CHECKS PASSED
python3 tools/sync_fallback.py     # after editing locales/en.json or a page
```

## Credits and licences
- Fonts: Noto Sans and Noto Serif (SIL Open Font License), loaded from Google Fonts.
- Icons and the dombra-string logo are drawn for this site as inline SVG.
- Code: first version generated with bolt.new; reviewed, corrected and extended with Claude; all content provided and reviewed by the owner.

## Privacy
No accounts, no tracking cookies, no analytics, no personal data collected. Only language and theme are stored in the browser. Google Fonts receives the visitor's IP address when a page loads (stated on the Contact page).
