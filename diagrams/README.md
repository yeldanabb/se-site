# Diagrams (Mermaid sources)

Open each `.mmd` file on https://mermaid.live to render it and export PNG or SVG for the report.

- `sitemap.mmd` – pages and links
- `sequence-language-switch.mmd` – what happens when a visitor changes language
- `components.mmd` – main components

**Design vs. implementation:** these diagrams are the Task 3 design. In the built site the components are the files `js/i18n.js` (I18N), `js/theme.js` (Theme), `js/nav.js` (Nav), `js/reveal.js` (Reveal) and `js/main.js` (shell and wiring). The design's separate `StorageHelper` ended up as small `localStorage` helpers inside `i18n.js` and `theme.js`. Mention this difference in the report; it is a normal result of implementation.
