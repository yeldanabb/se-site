/* main.js — boots the page.
 *
 * 1. Injects the shared header and footer (written once, here) into every
 *    page's #site-header / #site-footer placeholders.
 * 2. Builds the e-mail link from parts so the address is not plain text in HTML.
 * 3. Wires language buttons, theme toggle, hamburger menu, project cards.
 * 4. Loads the language, then starts the scroll reveal.
 */
(function () {
  'use strict';

  var EMAIL_USER = 'eldanabalseit670';
  var EMAIL_DOMAIN = 'gmail.com';

  var PAGES = [
    ['index.html', 'nav.home'],
    ['education.html', 'nav.education'],
    ['subjects.html', 'nav.subjects'],
    ['interests.html', 'nav.interests'],
    ['projects.html', 'nav.projects'],
    ['plans.html', 'nav.plans'],
    ['contact.html', 'nav.contact']
  ];

  function root() {
    return window.I18N.base || '';
  }

  function currentPage() {
    return window.location.pathname.split('/').pop() || 'index.html';
  }

  /* ---------- header ---------- */

  var SUN = '<svg class="icon icon-sun" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  var MOON = '<svg class="icon icon-moon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  var BURGER = '<svg class="icon icon-burger" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
  var CLOSE = '<svg class="icon icon-close" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';

  function buildHeader() {
    var host = document.getElementById('site-header');
    if (!host) return;
    var base = root();

    var langButtons = window.I18N.SUPPORTED.map(function (code) {
      return '<button type="button" class="lang-btn" data-lang-btn="' + code + '" lang="' + code +
        '" aria-pressed="false">' + code.toUpperCase() + '</button>';
    }).join('');

    var links = PAGES.map(function (p) {
      return '<li><a href="' + base + p[0] + '" data-nav="' + p[0] + '" data-i18n="' + p[1] + '"></a></li>';
    }).join('');

    host.innerHTML =
      '<div class="header-inner">' +
        '<a class="brand" href="' + base + 'index.html">' +
          '<span class="brand-mark" aria-hidden="true"><span class="string string-a"></span><span class="string string-b"></span></span>' +
          '<span class="brand-text">' +
            '<span class="brand-name">Yeldana</span>' +
            '<span class="brand-tagline" data-i18n="brand.tagline"></span>' +
          '</span>' +
        '</a>' +
        '<nav id="site-nav" class="site-nav" data-i18n-attr="aria-label:nav.site">' +
          '<ul class="nav-list">' + links + '</ul>' +
        '</nav>' +
        '<div class="header-controls">' +
          '<div class="lang-switch" role="group" data-i18n-attr="aria-label:nav.lang">' + langButtons + '</div>' +
          '<button type="button" class="icon-btn" data-theme-toggle aria-pressed="false" data-i18n-attr="aria-label:theme.toDark;title:theme.toDark">' + SUN + MOON + '</button>' +
          '<button type="button" class="icon-btn nav-toggle" data-nav-toggle aria-expanded="false" aria-controls="site-nav" data-i18n-attr="aria-label:nav.menuOpen">' + BURGER + CLOSE + '</button>' +
        '</div>' +
      '</div>';

    var page = currentPage();
    var navLinks = host.querySelectorAll('[data-nav]');
    for (var i = 0; i < navLinks.length; i++) {
      if (navLinks[i].getAttribute('data-nav') === page) {
        navLinks[i].setAttribute('aria-current', 'page');
      }
    }

    var buttons = host.querySelectorAll('[data-lang-btn]');
    for (var j = 0; j < buttons.length; j++) {
      buttons[j].addEventListener('click', function () {
        window.I18N.setLang(this.getAttribute('data-lang-btn'));
      });
    }
  }

  /* ---------- footer ---------- */

  function buildFooter() {
    var host = document.getElementById('site-footer');
    if (!host) return;
    host.innerHTML =
      '<div class="footer-inner">' +
        '<div class="footer-brand">' +
          '<span class="brand-mark" aria-hidden="true"><span class="string string-a"></span><span class="string string-b"></span></span>' +
          '<span class="footer-name">Yeldana</span>' +
        '</div>' +
        '<p class="footer-tagline" data-i18n="footer.tagline"></p>' +
        '<div class="footer-divider" aria-hidden="true"></div>' +
        '<p class="footer-meta">&copy; ' + new Date().getFullYear() + ' Yeldana · ' +
          '<span data-i18n="footer.built"></span> <span data-i18n="footer.ai"></span></p>' +
        '<p class="footer-meta"><a href="' + root() + 'contact.html#privacy" data-i18n="contact.privacy.title"></a></p>' +
      '</div>';
  }

  /* ---------- e-mail assembled from parts ---------- */

  function buildEmailLinks() {
    var address = EMAIL_USER + '@' + EMAIL_DOMAIN;
    var links = document.querySelectorAll('[data-email-link]');
    for (var i = 0; i < links.length; i++) {
      links[i].setAttribute('href', 'mailto:' + address);
      links[i].textContent = address;
    }
    var copies = document.querySelectorAll('[data-email-copy]');
    for (var j = 0; j < copies.length; j++) {
      copies[j].setAttribute('data-email-value', address);
    }
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.appendChild(area);
      area.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (e) { ok = false; }
      area.remove();
      return ok ? resolve() : reject(new Error('copy failed'));
    });
  }

  function initCopyEmail() {
    var buttons = document.querySelectorAll('[data-email-copy]');
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener('click', function () {
        var btn = this;
        var label = btn.querySelector('.copy-label');
        copyText(btn.getAttribute('data-email-value')).then(function () {
          if (!label) return;
          label.setAttribute('data-i18n', 'contact.copied');
          window.I18N.translate(label);
          window.setTimeout(function () {
            label.setAttribute('data-i18n', 'contact.copy');
            window.I18N.translate(label);
          }, 1800);
        }).catch(function () { /* the mailto link above still works */ });
      });
    }
  }

  /* ---------- project cards (button: click, Enter, Space) ---------- */

  function initProjectCards() {
    var cards = document.querySelectorAll('.project-card');
    for (var i = 0; i < cards.length; i++) {
      (function (card) {
        var toggle = card.querySelector('.project-toggle');
        var panel = card.querySelector('.project-details');
        if (!toggle || !panel) return;
        toggle.addEventListener('click', function () {
          var open = toggle.getAttribute('aria-expanded') !== 'true';
          toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
          card.classList.toggle('is-open', open);
          panel.hidden = !open;
        });
      })(cards[i]);
    }
  }

  /* ---------- boot ---------- */

  function boot() {
    try {
      buildHeader();
      buildFooter();
      buildEmailLinks();
      window.Theme.init();
      window.Nav.init();
      initProjectCards();
      initCopyEmail();
    } catch (err) {
      console.error('[main] setup failed:', err);
    }

    window.I18N.init().catch(function (err) {
      console.error('[main] language setup failed:', err);
    }).then(function () {
      try {
        window.Reveal.init();
      } catch (err) {
        window.Reveal.showAll();
      }
      // If the page was opened with #hash (for example #privacy), jump there
      // now that the text and layout exist.
      if (window.location.hash) {
        var target = document.getElementById(window.location.hash.slice(1));
        if (target) target.scrollIntoView();
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
