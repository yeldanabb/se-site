# AI exchange 01 – bolt.new master prompt (implementation)

- **Tool:** bolt.new (free plan)
- **Purpose:** implementation (first version of the whole site)
- **Date:** [fill in the date you ran it]
- **Status of this file:** reconstructed from the prompt prepared for you in the "Step 3" document. **Check that it matches what you actually pasted into bolt.new. If your paste was different, replace the text below with your exact paste.** The assignment requires the exact prompt.

## Prompt (exact text prepared for bolt.new)

```text
Build a personal website for a university student named Yeldana, as a static multi-page website with plain HTML, CSS and vanilla JavaScript. Do NOT use React, Vue, Vite components, Tailwind, Bootstrap or any other framework or UI library. No backend, no database, no build step for the site itself. All files must be uploadable as-is to a free shared PHP host (InfinityFree, folder htdocs).

GOAL
A warm, personal, modern site that feels like a personal digital identity, not a generic corporate CV. Creative but not overloaded.

LANGUAGES (most important requirement)
- Three complete languages: Kazakh (kk), Russian (ru), English (en). English is the default fallback.
- Put ALL visible text in three JSON files: locales/en.json, locales/ru.json, locales/kk.json. They must contain exactly the same keys. HTML contains no translated text except English fallback text.
- Mark translatable elements with data-i18n="key" (and data-i18n-attr for aria-label, alt, placeholder, title).
- js/i18n.js chooses language in this order: URL parameter ?lang=, then localStorage, then browser language if kk/ru/en, then en. It loads the JSON with fetch, replaces all text, updates document.title, the meta description, the <html lang> attribute and aria-labels, saves the choice, and updates the URL parameter without reloading.
- Language selector with three buttons KK | RU | EN in the header of EVERY page, visible on mobile too. The active language is marked with aria-pressed. All internal links must keep the ?lang= value.
- If a key is missing, show the English text and log a console warning. If the JSON fetch fails, keep the page usable.
- Write the Russian and Kazakh translations yourself as drafts (the owner will review them). Use correct Kazakh letters (ә ғ қ ң ө ұ ү һ і). Use UTF-8 and <meta charset="utf-8">.
- Keep the structure ready so a fourth language (fr.json) can be added later by adding one file and one button.

PAGES (same header, nav, language selector and footer on all)
index.html (Home), education.html, subjects.html, interests.html, projects.html (projects and skills), plans.html, contact.html (contact, links, privacy statement), 404.html (friendly page with a link home). Shared header/footer must be written once and injected by js/main.js. Navigation: horizontal on desktop, hamburger menu below 768 px, aria-current on the active page, keyboard accessible.

FILE STRUCTURE
css/styles.css, js/main.js, js/i18n.js, js/nav.js, js/theme.js, js/reveal.js, locales/*.json, assets/img/, assets/icons/, README.md, AGENTS.md, .htaccess (ErrorDocument 404 /404.html).

DESIGN DIRECTION
- Mood: warm, personal, professional, modern.
- Palette as CSS variables: dark navy, soft blue (primary), off-white, subtle lavender accent. Provide a light theme (off-white background, navy text) and a dark theme (dark navy background, off-white text) with a toggle button; remember the choice in localStorage and respect prefers-color-scheme at first visit.
- Typography: Google Fonts Noto Serif for headings and Noto Sans for body (full Cyrillic and Kazakh coverage). Include the cyrillic and cyrillic-ext subsets. Give fallback font stacks.
- Signature element: two thin parallel horizontal lines used as section dividers and in the logo, inspired by the two strings of the dombra, that gently vibrate on hover. Optional soft hand-drawn style underline accents (the owner likes drawing).
- Medium animations: smooth page transitions, reveal on scroll (IntersectionObserver), subtle hover effects, animated project cards (lift and tilt), a gentle animated gradient or floating shapes in the hero. Everything must be disabled or minimal under prefers-reduced-motion.
- Layout: mobile-first, works from 360 px to 1920 px with no horizontal scroll. Generous spacing, rounded cards, clear hierarchy.
- Accessibility: semantic HTML (header, nav, main, section, footer), one h1 per page, WCAG AA contrast, visible focus outline, skip-to-content link, meaningful alt text from translation keys, labels for buttons.

CONTENT (use only these facts, invent nothing, no fake numbers, no fake awards, no testimonials)
Name shown: Yeldana (first name only).
Tagline: Information Systems student, AI and data enthusiast.
Home: short warm intro (2-3 sentences) built from the facts below, two buttons (See projects, Contact me), portrait placeholder (assets/img/portrait.jpg with a frame and alt text key), cards linking to Education, Subjects, Projects, Plans.
Education (vertical animated timeline): Daryn School, Kokshetau, Kazakhstan, graduated 2023 with Altyn Belgi distinction; Kazakhstan-British Technical University (KBTU), Information Systems, 4th year; one semester at Brno University of Technology, Faculty of Information Technology, Czech Republic, through an academic mobility program (international academic environment, studied with students from different backgrounds); next step: planned master's study. Do not add dates that are not given.
Subjects (6 cards with a one-line description each): Databases (database design, SQL, relational models, data management through practical assignments); Algorithms and Data Structures (fundamental algorithms, data structures, problem solving, computational efficiency); Web Development (practical web applications, frontend and backend); Machine Learning (algorithms, data preprocessing, model training and evaluation); Computer Vision (image processing, object detection, vision models); Natural Language Processing (text processing, information retrieval, NLP techniques).
Interests and achievements: hobbies dombra, drawing, music. Achievements: Altyn Belgi graduate; 3rd place in the Republican Presidential Olympiad; winner of several academic olympiads in mathematics, chemistry and other subjects. Extracurricular: academic mobility semester at Brno University of Technology.
Projects (4 interactive cards that expand on click or keyboard): 1) CitySync, a web application for urban services and city-related information, Python, Django REST Framework, React, Vite. 2) Automatic License Plate Recognition (ALPR), computer vision project detecting vehicles and recognizing plate text, Python, YOLOv8, TrOCR. 3) Document Information Retrieval, BM25 and BM25F ranking algorithms, Python, NLP, information retrieval. 4) This website, a trilingual vibe-coded personal site built with bolt.new, plain HTML, CSS and JavaScript. Link to GitHub profile only: https://github.com/yeldanabb
Skills (grouped tags, NO percentage bars; use level words Comfortable / Practising / Learning as small labels): Programming: Python, SQL, JavaScript, TypeScript. Data: Pandas, NumPy, data analysis, data visualization. AI/ML: Scikit-learn, Machine Learning, NLP, Computer Vision, YOLO. Web: React, Django REST Framework, HTML, CSS. Tools: Git, GitHub, Power BI, Jupyter Notebook.
Plans: master's degree in Applied Data Analytics or a related AI / Data Science field; career in AI engineering and data science, especially machine learning applications in fintech and business analytics; long-term goal: build intelligent, data-driven products that solve real-world problems and combine technical knowledge with practical applications.
Contact: GitHub link above; email shown as a mailto link that js/main.js builds from separate parts (eldanabalseit670 + @ + gmail.com) so the address is not plain text in the HTML; LinkedIn link as a placeholder (#) with a TODO comment. NO phone, NO address, NO grades, NO documents.
Privacy statement (short, translated): the site has no accounts, collects no personal data from visitors, uses no tracking cookies, stores only language and theme in the browser, and publishes no private identifiers.

QUALITY RULES
- Clean, commented, maintainable code; content separated from presentation; no unused code, no placeholder lorem ipsum, no secrets, no external scripts except Google Fonts.
- Write a README.md and AGENTS.md (scope, structure, commands, conventions, acceptance criteria).
- Output the complete working site.
```

## Response (what bolt.new did)
bolt.new built the site in about ten steps (removed the Vite template, wrote the locale files, JavaScript modules, stylesheet, eight pages, README and AGENTS.md, then started a verification pass). The free-plan token limit was reached during the final verification step, with the message "You've hit the free plan's token limit for this month."

**To complete this file:** open the project chat in bolt.new and copy its full response log below this line (screenshots are also fine). The assignment asks for the complete response.

[PASTE THE COMPLETE BOLT.NEW RESPONSE HERE]

## My evaluation
- **Used:** file structure, JSON-based i18n design, shared header/footer injection, CSS design tokens, dombra-string divider, reveal-on-scroll, README/AGENTS structure.
- **Problems found:** see `03_review_findings.md` (infinite recursion on language switch, non-rendering portrait, content invisible without JavaScript, template leftovers, translation errors, unsupported claims).
- **Changes made:** see `03_review_findings.md`.
- **Verification:** browser tests in `docs/03_test_report.md`.
