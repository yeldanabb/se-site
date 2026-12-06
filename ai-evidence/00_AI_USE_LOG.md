# AI use log (TSIS #01)

Fill the **Date**, **Exact prompt** and **Full response** links with your own material. The assignment requires at least 6 meaningful exchanges covering planning, implementation, testing, debugging, refactoring and review, with exact prompts and complete responses. Export each chat to a file in this folder.

| # | Date | Tool | Purpose | Prompt (summary) | Output used | Problems found | Changes made | Verification | Full text |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [date] | Claude | Planning | Plan the assignment from the lecture slides: steps, schedule, package | Step plan, package names, schedule | Schedule assumed more days than were left | Compressed plan | Compared with slides 41–50 of the lesson | [file] |
| 2 | [date] | Claude | Planning | Write requirements, user stories, backlog, content inventory, privacy and risk tables | `docs/01_requirements.md` | Placeholders needed real data | Filled personal facts | Checked against Task 1 and 2 lists | [file] |
| 3 | [date] | Claude | Planning / design | Sitemap, wireframes, Mermaid diagrams, architecture, decisions | `docs/02_design.md`, `diagrams/*.mmd` | Chose plain HTML/JS instead of React | Added design decisions D-01 to D-04 | Diagrams rendered on mermaid.live [do this] | [file] |
| 4 | [date] | bolt.new | Implementation | Master prompt for the whole site (`01_bolt_master_prompt.md`) | File structure, i18n design, shell, CSS tokens | See `03_review_findings.md` F-01 to F-14 | See same file | Browser tests | [file] |
| 5 | 5 Dec 2026 | Claude | Review, debugging, refactoring | Review and repair of the bolt.new output (`03_review_findings.md`) | Rewritten site, tools | Several, see findings | All findings addressed | `tools/check_site.py`: ALL CHECKS PASSED | [chat transcript] |
| 6 | 5 Dec 2026 | Claude | Testing | 53 browser tests in headless Chromium (`docs/03_test_report.md`) | `tools/e2e_test.py`, report | Test found a console warning before the first dictionary loaded | Fixed in `i18n.js` | Tests re-run: 53/53 | [chat transcript] |
| 7 | [date] | [agent] | Review (Task 7) | [Your own code-review prompt on the final repo] | [3 accepted, 1 corrected, 1 rejected] | | | | [file] |

Prepared-but-not-run prompts: `02_bolt_followup_prompts_not_run.md` (bolt.new limit reached).
