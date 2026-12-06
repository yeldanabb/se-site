"""Browser tests (Playwright). Run from the repository root:

    pip install playwright && playwright install chromium
    python3 tools/e2e_test.py

Starts a local server on port 8765 that also serves 404.html for unknown URLs.
Google Fonts requests are ignored because they need internet.
"""
import json, threading, http.server, socketserver, os, sys, re
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_error(self, code, message=None, explain=None):
        if code == 404 and os.path.exists('404.html'):
            data = open('404.html', 'rb').read()
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers(); self.wfile.write(data)
        else:
            super().send_error(code, message, explain)

socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.TCPServer(('127.0.0.1', 8765), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = 'http://127.0.0.1:8765/'
PAGES = ['index', 'education', 'subjects', 'interests', 'projects', 'plans', 'contact']
results = []
IGNORE_404 = [False]
def rec(name, ok, detail=''):
    results.append((name, ok, detail))
    print(('PASS ' if ok else 'FAIL ') + name + (' — ' + detail if detail else ''))

def real_error(msg):
    # Google Fonts cannot load in this sandbox (no network): ignore those only.
    return not any(x in msg for x in ['status of 404 (Not Found)' if IGNORE_404[0] else '@@never@@', 'fonts.googleapis', 'fonts.gstatic', 'ERR_NAME_NOT_RESOLVED', 'ERR_INTERNET_DISCONNECTED', 'ERR_CONNECTION', 'Failed to load resource: net::ERR'])

with sync_playwright() as p:
    b = p.chromium.launch()
    errors = []
    def new_ctx(w=1280, h=900, **kw):
        ctx = b.new_context(viewport={'width': w, 'height': h}, **kw)
        pg = ctx.new_page()
        pg.on('console', lambda m: errors.append(f'{m.type}: {m.text}') if m.type in ('error', 'warning') else None)
        pg.on('pageerror', lambda e: errors.append('pageerror: ' + str(e)))
        return ctx, pg

    # T1: every page loads in each language, text replaced, html lang, title, no console errors
    for lang in ['en', 'ru', 'kk']:
        ctx, pg = new_ctx()
        for name in PAGES:
            errors.clear()
            pg.goto(f'{BASE}{name}.html?lang={lang}')
            pg.wait_for_load_state('networkidle')
            html_lang = pg.evaluate('document.documentElement.lang')
            h1 = pg.inner_text('h1')
            title = pg.title()
            bad = [e for e in errors if real_error(e)]
            empty = pg.evaluate("[...document.querySelectorAll('[data-i18n]')].filter(e=>!e.textContent.trim()).length")
            ok = html_lang == lang and h1.strip() and title.strip() and not bad and empty == 0
            rec(f'T1 {name}.html lang={lang}', ok, f'h1="{h1}" title="{title[:40]}" errors={bad[:2]} empty={empty}')
        ctx.close()

    # T2: language switching keeps page, updates url/title/lang, persists to next page
    ctx, pg = new_ctx()
    pg.goto(BASE + 'education.html?lang=en'); pg.wait_for_load_state('networkidle')
    pg.click('[data-lang-btn="kk"]'); pg.wait_for_timeout(300)
    rec('T2a switch to KK stays on page', pg.url.endswith('education.html?lang=kk') and pg.evaluate('document.documentElement.lang') == 'kk', pg.url)
    rec('T2b KK h1 text', pg.inner_text('h1') == 'Білім', pg.inner_text('h1'))
    rec('T2c aria-pressed', pg.get_attribute('[data-lang-btn="kk"]', 'aria-pressed') == 'true' and pg.get_attribute('[data-lang-btn="en"]', 'aria-pressed') == 'false')
    pg.click('a[data-nav="projects.html"]') if pg.is_visible('a[data-nav="projects.html"]') else None
    pg.wait_for_load_state('networkidle')
    rec('T2d language persists via link', 'lang=kk' in pg.url and pg.evaluate('document.documentElement.lang') == 'kk', pg.url)
    pg.click('[data-lang-btn="ru"]'); pg.wait_for_timeout(300)
    pg.goto(BASE + 'plans.html'); pg.wait_for_load_state('networkidle')
    rec('T2e remembered across visit (localStorage)', pg.evaluate('document.documentElement.lang') == 'ru', pg.url)
    ctx.close()

    # T3: no horizontal scroll at several widths in all languages
    for lang in ['en', 'ru', 'kk']:
        for w in [360, 768, 1100, 1920]:
            ctx, pg = new_ctx(w=w)
            worst = 0
            for name in PAGES + ['404']:
                pg.goto(f'{BASE}{name}.html?lang={lang}'); pg.wait_for_load_state('networkidle')
                over = pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth')
                worst = max(worst, over)
            rec(f'T3 no horizontal scroll {lang} {w}px', worst <= 0, f'max overflow={worst}')
            ctx.close()

    # T4: theme toggle persists, no flash (data-theme set before body)
    ctx, pg = new_ctx(color_scheme='light')
    pg.goto(BASE + 'index.html'); pg.wait_for_load_state('networkidle')
    t0 = pg.evaluate("document.documentElement.getAttribute('data-theme')")
    pg.click('[data-theme-toggle]')
    t1 = pg.evaluate("document.documentElement.getAttribute('data-theme')")
    pg.reload(); pg.wait_for_load_state('networkidle')
    t2 = pg.evaluate("document.documentElement.getAttribute('data-theme')")
    rec('T4 theme toggle + persistence', (t0, t1, t2) == ('light', 'dark', 'dark'), f'{t0}->{t1}->{t2}')
    ctx.close()
    ctx, pg = new_ctx(color_scheme='dark')
    pg.goto(BASE + 'index.html'); pg.wait_for_load_state('networkidle')
    rec('T4b follows system dark preference on first visit', pg.evaluate("document.documentElement.getAttribute('data-theme')") == 'dark')
    ctx.close()

    # T5: mobile menu open/close with keyboard
    ctx, pg = new_ctx(w=360, h=740)
    pg.goto(BASE + 'index.html?lang=en'); pg.wait_for_load_state('networkidle')
    vis0 = pg.is_visible('#site-nav')
    pg.focus('[data-nav-toggle]'); pg.keyboard.press('Enter')
    vis1 = pg.is_visible('#site-nav'); exp = pg.get_attribute('[data-nav-toggle]', 'aria-expanded')
    label_open = pg.get_attribute('[data-nav-toggle]', 'aria-label')
    pg.keyboard.press('Escape')
    vis2 = pg.is_visible('#site-nav'); exp2 = pg.get_attribute('[data-nav-toggle]', 'aria-expanded')
    focus_back = pg.evaluate("document.activeElement.hasAttribute('data-nav-toggle')")
    rec('T5 hamburger: hidden, Enter opens, Escape closes, focus returns', (vis0, vis1, exp, vis2, exp2, focus_back) == (False, True, 'true', False, 'false', True), f'{(vis0, vis1, exp, vis2, exp2, focus_back)} label={label_open}')
    ctx.close()

    # T6: aria-current + skip link + keyboard focus visible
    ctx, pg = new_ctx(w=1280)
    pg.goto(BASE + 'subjects.html?lang=en'); pg.wait_for_load_state('networkidle')
    cur = pg.evaluate("document.querySelector('[aria-current=page]')?.getAttribute('data-nav')")
    rec('T6a aria-current on active page', cur == 'subjects.html', str(cur))
    pg.keyboard.press('Tab')
    first = pg.evaluate("document.activeElement.className")
    rec('T6b first Tab stop is the skip link', 'skip-link' in first, first)
    outline = pg.evaluate("getComputedStyle(document.activeElement).outlineStyle")
    rec('T6c focus outline visible', outline != 'none', outline)
    ctx.close()

    # T7: project cards expand with keyboard, name preserved
    ctx, pg = new_ctx(w=1280)
    pg.goto(BASE + 'projects.html?lang=en'); pg.wait_for_load_state('networkidle')
    btn = pg.locator('.project-toggle').first
    btn.focus(); pg.keyboard.press('Enter')
    exp = btn.get_attribute('aria-expanded'); vis = pg.locator('.project-details').first.is_visible()
    pg.keyboard.press('Space')
    exp2 = btn.get_attribute('aria-expanded')
    rec('T7 project card opens with Enter, closes with Space', (exp, vis, exp2) == ('true', True, 'false'), f'{(exp, vis, exp2)}')
    ctx.close()

    # T8: email built by JS, copy button, privacy anchor
    ctx, pg = new_ctx(w=1280)
    ctx.grant_permissions(['clipboard-read', 'clipboard-write'])
    pg.goto(BASE + 'contact.html?lang=en'); pg.wait_for_load_state('networkidle')
    href = pg.get_attribute('[data-email-link]', 'href')
    raw = open(ROOT + '/contact.html', encoding='utf-8').read()
    rec('T8a mailto built by JS, absent from raw HTML', href == 'mailto:eldanabalseit670@gmail.com' and 'eldanabalseit670@gmail.com' not in raw, href)
    pg.click('[data-email-copy]'); pg.wait_for_timeout(300)
    copied = pg.inner_text('.copy-label')
    clip = pg.evaluate('navigator.clipboard.readText()')
    rec('T8b copy button feedback + clipboard', copied == 'Copied!' and clip == 'eldanabalseit670@gmail.com', f'{copied} / {clip}')
    ctx.close()

    # T9: 404 served for a deep URL still styles, translates and links home
    ctx, pg = new_ctx(w=1280)
    errors.clear(); IGNORE_404[0] = True
    resp = pg.goto(BASE + 'no/such/page?lang=kk'); pg.wait_for_load_state('networkidle')
    h1 = pg.inner_text('h1'); bad = [e for e in errors if real_error(e)]
    href = pg.get_attribute('.nf-wrap a', 'href')
    css_ok = pg.evaluate("getComputedStyle(document.body).backgroundColor") != 'rgba(0, 0, 0, 0)'
    nav_link = pg.get_attribute('a[data-nav="index.html"]', 'href')
    rec('T9 404 on deep URL: status, KK text, css, links', resp.status == 404 and h1 == 'Бет табылмады' and css_ok and href.startswith('/index.html') and nav_link.startswith('/index.html') and not bad, f'status={resp.status} h1={h1} href={href} nav={nav_link} err={bad[:2]}')
    ctx.close(); IGNORE_404[0] = False

    # T10: failure handling: missing kk.json -> English text stays, notice shown, page usable
    ctx, pg = new_ctx(w=1280)
    pg.route('**/locales/kk.json', lambda r: r.fulfill(status=404, body='nope'))
    pg.goto(BASE + 'index.html?lang=kk'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(300)
    h1 = pg.inner_text('.hero-tagline'); note = pg.locator('#i18n-notice').count()
    rec('T10a missing kk.json: English fallback + notice', 'Information Systems' in h1 and note == 1, f'{h1[:40]} notice={note}')
    ctx.close()
    ctx, pg = new_ctx(w=1280)
    pg.route('**/locales/*.json', lambda r: r.abort())
    pg.goto(BASE + 'education.html'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(300)
    h2 = pg.inner_text('.timeline h2').strip()
    vis = pg.evaluate("[...document.querySelectorAll('.reveal')].every(e=>getComputedStyle(e).opacity==='1')")
    rec('T10b all JSON fail: page still readable (static English) and visible', h2 == 'Daryn School' and vis, f'{h2} reveal_visible={vis}')
    ctx.close()

    # T11: JS disabled -> content visible
    ctx = b.new_context(viewport={'width': 1280, 'height': 900}, java_script_enabled=False)
    pg = ctx.new_page(); pg.goto(BASE + 'education.html')
    vis = pg.evaluate("1") if False else None
    shown = pg.is_visible('.timeline-item h2')
    rec('T11 no JavaScript: main content still visible (English)', shown)
    ctx.close()

    # T12: reduced motion shows content immediately
    ctx, pg = new_ctx(reduced_motion='reduce')
    pg.goto(BASE + 'subjects.html'); pg.wait_for_load_state('networkidle')
    allvis = pg.evaluate("[...document.querySelectorAll('.reveal')].every(e=>e.classList.contains('is-visible'))")
    rec('T12 prefers-reduced-motion: reveal disabled', allvis)
    ctx.close()

    # T13: images have alt, portrait renders
    ctx, pg = new_ctx(w=1280)
    pg.goto(BASE + 'index.html?lang=ru'); pg.wait_for_load_state('networkidle')
    nat = pg.evaluate("document.querySelector('.portrait-frame img').naturalWidth")
    alt = pg.get_attribute('.portrait-frame img', 'alt')
    rec('T13 portrait loads and alt translated', nat > 0 and alt == 'Портрет Елданы', f'natural={nat} alt={alt}')
    ctx.close()

    # screenshots
    os.makedirs(ROOT + '/docs/screenshots', exist_ok=True)
    for lang, theme, w, name in [('en','light',1280,'index'),('kk','dark',1280,'projects'),('ru','light',360,'index'),('kk','dark',360,'education')]:
        ctx, pg = new_ctx(w=w, h=900, color_scheme=theme)
        pg.goto(f'{BASE}{name}.html?lang={lang}'); pg.wait_for_load_state('networkidle')
        pg.evaluate("window.Reveal && window.Reveal.showAll()")
        pg.wait_for_timeout(700)
        pg.screenshot(path=ROOT + f'/docs/screenshots/{name}_{lang}_{theme}_{w}.png', full_page=True)
        ctx.close()
    b.close()

fails = [r for r in results if not r[1]]
print(f'\n{len(results)-len(fails)}/{len(results)} passed')
sys.exit(1 if fails else 0)
