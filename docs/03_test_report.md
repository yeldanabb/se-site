# Test report – TSIS #01 personal website

**Tested:** 5 December 2026, headless Chromium (Playwright 1.63) against a local server (`python3 -m http.server` equivalent that also serves `404.html` for unknown URLs).
**Not covered by these tests:** Google Fonts (the test machine had no internet, so fallback fonts were used), the live InfinityFree site, Safari/Firefox, real phones, Lighthouse. Do those yourself and add the results (see "Still to do").

## How to run
```
python3 tools/check_site.py      # static checks
pip install playwright && playwright install chromium
python3 tools/e2e_test.py        # 53 browser tests
```

## Results
Static check (`tools/check_site.py`): **ALL CHECKS PASSED** (locale JSON valid; 159 identical keys in en/ru/kk; all keys used and defined; one h1 per page; alt text; local links; no empty aria-labels; no phone-like numbers; no plain-text e-mail in HTML; no template leftovers).

Browser tests (`tools/e2e_test.py`): **53 / 53 passed**.

| Test | What it checks | Result |
|---|---|---|
| T1 (21 tests) | Each of 7 pages in en, ru, kk: `<html lang>`, h1, title, no empty translated elements, no console errors | Pass |
| T2 (5) | Language switch stays on the page, changes `lang`, `?lang=`, h1; `aria-pressed`; kept by links; remembered on the next visit | Pass |
| T3 (12) | No horizontal scroll at 360, 768, 1100, 1920 px in all languages, all 8 pages | Pass |
| T4 (2) | Theme toggle works and persists; follows system dark mode on first visit | Pass |
| T5 | Mobile menu: hidden, Enter opens, Escape closes, focus returns, label changes | Pass |
| T6 (3) | `aria-current`, skip link is first Tab stop, focus outline visible | Pass |
| T7 | Project card opens with Enter and closes with Space | Pass |
| T8 (2) | E-mail link built by JS and absent from the raw HTML; copy button feedback and clipboard | Pass |
| T9 | 404 served for a deep URL: status 404, Kazakh text, styles load, links absolute | Pass |
| T10 (2) | Missing `kk.json`: English stays and a notice appears; all JSON blocked: static English stays visible | Pass |
| T11 | JavaScript disabled: main content still visible | Pass |
| T12 | `prefers-reduced-motion`: reveal disabled | Pass |
| T13 | Portrait renders; alt text translated | Pass |

Screenshots: `docs/screenshots/`.

## Defect found by testing
- First run: 21 tests failed with the console warning `Missing key "theme.toDark"`. Cause: the theme button was translated before the first language file had loaded. Fix: `t()` returns an empty string silently until a dictionary exists. Second run: 53/53.

## Traceability (acceptance criteria → tests)
| AC | Test |
|---|---|
| AC-01, AC-02 | T2 |
| AC-03, AC-04, AC-05, AC-07, AC-08, AC-09, AC-10 | T1 (content present in all languages); check by eye on the live site |
| AC-06 | `check_site.py` (rel="noopener noreferrer" on external links) |
| AC-11, AC-12 | T3, T5 |
| AC-13 | T5, T6, T7 |
| AC-14 | `check_site.py` (alt text), T13 |
| AC-15 | T9, T10 |
| AC-16 | T10 |
| AC-17, AC-18 | T12 and manual check of animations |

## Still to do (owner)
1. Open the **live site** in all three languages on a phone and a desktop; confirm Kazakh letters (ә ғ қ ң ө ұ ү һ і) look right with Google Fonts.
2. Run Lighthouse (Chrome DevTools) on Home and Projects; record Performance, Accessibility, Best Practices scores.
3. Run an HTML validator (validator.w3.org) on one or two pages.
4. Ask one other person to find 3 pages from the Home page and switch language (NFR-02); record what they did.
5. Check one second browser (Firefox or Safari).
6. Add the final commit ID and launch date to `04_Demo.txt`.
