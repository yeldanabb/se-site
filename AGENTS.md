# AGENTS.md – working rules for coding agents

Trilingual (kk / ru / en) static personal site of Yeldana (KBTU, Information Systems). Plain HTML + CSS + vanilla JavaScript. No React, Vue, Vite, Tailwind or Bootstrap. No backend, no build step. Hosted on free shared hosting (InfinityFree), served from `htdocs/`.

## Scope
- Do not add frameworks, package managers, bundlers, analytics, tracking or external scripts. Google Fonts is the only external resource.
- No accounts, no forms that store data, no server code.
- Never add a phone number, address, grades, ID numbers, secrets or invented facts.

## Structure
- Pages in the repository root: `index`, `education`, `subjects`, `interests`, `projects`, `plans`, `contact`, `404` (`.html`).
- `css/styles.css`: design tokens at the top, light theme in `:root`, dark theme in `[data-theme="dark"]`.
- `js/theme-boot.js` (head), `i18n.js`, `theme.js`, `nav.js`, `reveal.js`, `main.js` (boot order in the page footer).
- `locales/{en,ru,kk}.json`: all visible text, identical key sets.
- `tools/`: `sync_fallback.py`, `check_site.py`.

## Commands
- Preview: `python3 -m http.server 8000`
- Before every commit: `python3 tools/sync_fallback.py` then `python3 tools/check_site.py` (must print ALL CHECKS PASSED).

## Conventions
1. **Text.** Every visible string is a key in all three locale files. In HTML use `data-i18n="key"` or `data-i18n-attr="attr:key;attr2:key"`. Never hard-code translated text. The only English string in JS is the "could not load language" notice, which cannot come from a file that failed to load.
2. **English in the HTML.** Pages carry English text inside the elements as a fallback. Do not edit it by hand; edit `en.json` and run `tools/sync_fallback.py`.
3. **Shared shell.** Header and footer are written once, in `js/main.js`. Pages contain empty placeholders.
4. **Page head.** Each page sets `data-title-key` and `data-desc-key` on `<html>`.
5. **Email.** Never as plain text in HTML. `js/main.js` builds it from parts.
6. **Accessibility.** One h1 per page, semantic landmarks, `aria-current`, visible focus, skip link, alt text from keys, WCAG AA contrast in both themes. Do not put an `aria-label` on a button that already has visible text.
7. **Motion.** Subtle, and disabled under `prefers-reduced-motion`. Content must stay visible without JavaScript.
8. **Languages.** Kazakh must use the correct letters (ә ғ қ ң ө ұ ү һ і) but never insert a letter just to make a check pass. Russian and Kazakh texts are reviewed by the owner. Russian uses feminine forms for the author; confirm with the owner.
9. **Skill levels** on the Projects page are the owner's self-assessment; do not change them without being asked.

## Acceptance criteria (see docs/01_requirements.md)
AC-01/02 language switching · AC-03/04 education and subjects · AC-05/06 projects and links · AC-07/08 interests and plans · AC-09/10 contact and privacy · AC-11/12 mobile · AC-13/14 keyboard and alt text · AC-15/16 error handling · AC-17/18 animation and reduced motion.

## Review checklist for agents
Check against requirements, security, accessibility and maintainability. Report findings. Do not change content or translations unless asked, and never claim something works without running the checks.
