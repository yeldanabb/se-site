# AI exchange 03 – review and repair of the bolt.new output (Claude)

- **Tool:** Claude (Anthropic) in a chat session, with a sandbox that can run code and a headless browser
- **Purposes:** review, debugging, refactoring, testing
- **Date:** 5 December 2026
- **Input:** the project exported from bolt.new (`se-site.zip`, 23 files)
- **Prompt (summary):** "Recover the files, recover the prompts that were meant for bolt, rewrite the files, add something, fix them and send them back." The complete conversation is the exact prompt and response; **export or copy it from the chat into this folder** (for example `03_claude_chat_transcript.md`).

## How the review was done
1. Read every file.
2. Reproduced suspected defects in the **original** bolt.new output with a headless Chromium browser (Playwright) on a local server.
3. Rebuilt the files, then ran `tools/check_site.py` and `tools/e2e_test.py` (results in `docs/03_test_report.md`).

## Findings and decisions
Status values: **Accepted** = the finding was valid and fixed as proposed. **Corrected** = the AI output was partly right and I changed it. **Rejected** = the change should not be made.
Confirmed means reproduced in the browser on the original files. Review means found by reading the code.

| ID | Finding in the bolt.new output | Evidence | Decision |
|---|---|---|---|
| F-01 | Clicking a language button throws "Maximum call stack size exceeded": the listener in `main.js` calls `I18N.apply()`, which calls all listeners again. | Confirmed (2 errors per click) | Accepted. Split into `translate()` (no side effects) and `apply()`; listeners no longer call `apply()`. |
| F-02 | `portrait.jpg` is really an SVG file with a .jpg name, so the browser does not draw it. | Confirmed (`naturalWidth` = 0) | Accepted. Replaced by a real `portrait-placeholder.svg`; README explains how to use the real photo. |
| F-03 | Without JavaScript (or if a script fails) the pages are blank: elements have no text and `.reveal` hides everything. | Confirmed (empty `main`, content not visible) | Accepted. English text is now written into the HTML by `tools/sync_fallback.py`; `.reveal` is hidden only when `<html class="js">`. |
| F-04 | Template leftovers: `.bolt/config.json` (template: vite), `package-lock.json`, and `og:image` / `twitter:image` pointing to `bolt.new/static/og_default.png`. | Review | Accepted. All removed; `check_site.py` fails if they come back. |
| F-05 | Boot order race: an inline script calls `I18N.init()` while the header is built later on `DOMContentLoaded`, so buttons may not be marked and text may be missing. | Review | Accepted. One boot function in `main.js`: build shell, set up, then load language, then reveal. |
| F-06 | Accessibility: project cards put an `<h2>` inside a `<button>` (invalid), and an `aria-label` on the button replaced the project title for screen readers; several `<section aria-label="">` have empty names. | Review | Accepted. Heading contains the button; no aria-label on text buttons; empty labels removed. |
| F-07 | Contrast: hover and focus colours use lavender `#a99ae0` on the off-white background. | Calculated: 2.30:1 (needs 3:1 for focus rings, 4.5:1 for text) | Accepted. New tokens: hover 7.70:1, focus 5.00:1 (light). |
| F-08 | Menu wraps to extra rows between 768 and 1100 px (header grows to 99 px in English and 138 px in Kazakh at 768 px). | Confirmed | Accepted. The full menu now starts at 1100 px; the hamburger covers everything below. |
| F-09 | LinkedIn link is a dead `#`. | Review | Accepted. Card removed until a real URL exists (commented template left in `contact.html`). |
| F-10 | Privacy statement says nothing about Google Fonts, which receives visitors' IP addresses. | Review | Accepted. Added a third paragraph in all languages. |
| F-11 | Footer says "Handmade ... vibe-coded with bolt.new", which contradicts itself, and the Russian text says "заговорено с bolt.new" (meaningless). | Review | **Corrected.** The disclosure stays, but the wording is now accurate: "Vibe-coded with AI assistance (bolt.new and Claude)" in all three languages. |
| F-12 | Kazakh draft errors: «курсцем», «Брноодағы», «Сурет салық келеді», «технологиялық» (should be «техникалық» for both KBTU and Brno), awkward «қуат жинаудың жолым». | Review (owner to confirm as native speaker) | **Corrected.** Rewritten; owner must still read all Kazakh and Russian text. |
| F-13 | Unsupported claims added by the AI: "Bachelor's degree", "recharge", "soft hand-drawn sketches", "I love learning something new every day". | Review against the facts supplied by the owner | **Corrected.** Replaced by statements that appear in the owner's own material. |
| F-14 | To satisfy its own check for the Kazakh letter «һ», bolt.new inserted the formal conjunction «һәм» into two sentences. | Seen in the bolt.new log; present in `kk.json` | **Rejected.** The check only needs letters to display correctly. «һәм» was replaced by «және», the normal word. |

For the report, choose 3 Accepted, 1 Corrected and 1 Rejected from this table (for example F-01, F-02, F-07 / F-11 / F-14) and write one or two sentences about why for each. Check each one yourself in the browser before you cite it.

## Additions made during the rewrite (not bolt.new output)
- Home page "Highlights" and an Interests "Languages" section (from facts you gave but bolt.new did not use).
- Three-step skill dots with the legend "levels are my own assessment" instead of plain labels.
- `tools/check_site.py`, `tools/sync_fallback.py`, `tools/e2e_test.py`.
- Language load failure notice and static English fallback.
- Copy-email fallback for browsers without the Clipboard API.

## Open points for the owner
- Levels in the skills section (Comfortable / Practising / Learning) were chosen by bolt.new; confirm or change them.
- Russian uses feminine forms for you ("студентка", "окончила"); change them if you prefer other forms.
- The English name "Kazakh-British Technical University" is the official English name; your notes said "Kazakhstan-British". Check which you want.
- Olympiad years and subjects are not on the site; add them if you can prove them.
