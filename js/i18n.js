/* i18n.js — three-language support (kk / ru / en), English as fallback.
 *
 * Language is chosen in this order:
 *   1. ?lang= URL parameter
 *   2. localStorage
 *   3. browser language (if kk / ru / en)
 *   4. English
 *
 * Markup:
 *   data-i18n="key"                      -> replaces textContent
 *   data-i18n-attr="attr:key;attr2:key"  -> sets attributes (alt, aria-label, title ...)
 *
 * The HTML ships English text already (see tools/sync_fallback.py), so a page
 * stays readable even if a JSON file cannot be loaded.
 *
 * Adding a fourth language: add locales/<code>.json and the code to SUPPORTED.
 */
(function () {
  'use strict';

  var SUPPORTED = ['kk', 'ru', 'en'];
  var FALLBACK = 'en';
  var STORAGE_KEY = 'site-lang';

  // Site root, derived from where this script was loaded (works on /404.html
  // when it is served for a deep URL, and in a sub-folder).
  var BASE = '';
  if (document.currentScript && document.currentScript.src) {
    BASE = new URL('../', document.currentScript.src).href;
  }

  var currentLang = FALLBACK;
  var dictionaries = {};
  var listeners = [];

  /* ---------- helpers ---------- */

  function normalize(code) {
    if (!code) return null;
    var base = String(code).toLowerCase().split(/[-_]/)[0]; // "kk-KZ" -> "kk"
    return SUPPORTED.indexOf(base) !== -1 ? base : null;
  }

  function browserLang() {
    var list = navigator.languages && navigator.languages.length
      ? navigator.languages
      : [navigator.language];
    for (var i = 0; i < list.length; i++) {
      var match = normalize(list[i]);
      if (match) return match;
    }
    return null;
  }

  function urlLang() {
    try {
      return normalize(new URLSearchParams(window.location.search).get('lang'));
    } catch (e) {
      return null;
    }
  }

  function storedLang() {
    try {
      return normalize(window.localStorage.getItem(STORAGE_KEY));
    } catch (e) {
      return null;
    }
  }

  function saveLang(lang) {
    try {
      window.localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) { /* the choice just will not persist */ }
  }

  function loadDictionary(lang) {
    if (dictionaries[lang]) return Promise.resolve(dictionaries[lang]);
    return fetch(BASE + 'locales/' + lang + '.json').then(function (res) {
      if (!res.ok) throw new Error('HTTP ' + res.status + ' for ' + lang + '.json');
      return res.json();
    }).then(function (dict) {
      dictionaries[lang] = dict;
      return dict;
    });
  }

  /* ---------- translation ---------- */

  function lookup(lang, key) {
    var dict = dictionaries[lang];
    return dict && Object.prototype.hasOwnProperty.call(dict, key) ? dict[key] : undefined;
  }

  /* Translated string for the current language, falling back to English.
   * Returns '' when the key exists nowhere (callers then keep existing text). */
  function t(key) {
    // Before the first dictionary arrives there is nothing to look up yet.
    if (!dictionaries[currentLang] && !dictionaries[FALLBACK]) return '';
    var value = lookup(currentLang, key);
    if (value === undefined && currentLang !== FALLBACK) {
      console.warn('[i18n] Missing key "' + key + '" in "' + currentLang + '", using English.');
      value = lookup(FALLBACK, key);
    }
    if (value === undefined) {
      console.warn('[i18n] Missing key "' + key + '" everywhere.');
      return '';
    }
    return value;
  }

  /* Translate text and attributes inside root. Never touches the URL,
   * the title or the listeners, so it is safe to call from anywhere. */
  function translate(root) {
    var scope = root || document;
    var nodes = scope.querySelectorAll('[data-i18n]');
    if (scope.matches && scope.matches('[data-i18n]')) nodes = [scope].concat([].slice.call(nodes));
    for (var i = 0; i < nodes.length; i++) {
      var text = t(nodes[i].getAttribute('data-i18n'));
      if (text) nodes[i].textContent = text;
    }

    var attrNodes = scope.querySelectorAll('[data-i18n-attr]');
    if (scope.matches && scope.matches('[data-i18n-attr]')) attrNodes = [scope].concat([].slice.call(attrNodes));
    for (var j = 0; j < attrNodes.length; j++) {
      var pairs = attrNodes[j].getAttribute('data-i18n-attr').split(';');
      for (var k = 0; k < pairs.length; k++) {
        var sep = pairs[k].indexOf(':');
        if (sep === -1) continue;
        var attr = pairs[k].slice(0, sep).trim();
        var value = t(pairs[k].slice(sep + 1).trim());
        if (attr && value) attrNodes[j].setAttribute(attr, value);
      }
    }
  }

  function applyMeta() {
    var root = document.documentElement;
    var titleKey = root.getAttribute('data-title-key');
    var descKey = root.getAttribute('data-desc-key');
    if (titleKey && t(titleKey)) document.title = t(titleKey);
    if (descKey && t(descKey)) {
      var meta = document.querySelector('meta[name="description"]');
      if (meta) meta.setAttribute('content', t(descKey));
    }
    root.setAttribute('lang', currentLang);
  }

  function markActiveButtons() {
    var buttons = document.querySelectorAll('[data-lang-btn]');
    for (var i = 0; i < buttons.length; i++) {
      var active = buttons[i].getAttribute('data-lang-btn') === currentLang;
      buttons[i].setAttribute('aria-pressed', active ? 'true' : 'false');
    }
  }

  /* Keep ?lang= in the address bar (no reload) so copied links keep the language. */
  function syncUrl() {
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', currentLang);
      window.history.replaceState(null, '', url);
    } catch (e) { /* non-fatal */ }
  }

  /* Internal page links keep the current ?lang= value. */
  function updateLinks() {
    var links = document.querySelectorAll('a[href]');
    for (var i = 0; i < links.length; i++) {
      var raw = links[i].getAttribute('href');
      if (!raw || raw.charAt(0) === '#') continue;
      try {
        var url = new URL(raw, document.baseURI);
        if (url.origin !== window.location.origin || !/\.html$/.test(url.pathname)) continue;
        url.searchParams.set('lang', currentLang);
        links[i].setAttribute('href', url.pathname + url.search + url.hash);
      } catch (e) { /* skip malformed href */ }
    }
  }

  function showLoadNotice() {
    if (document.getElementById('i18n-notice')) return;
    var box = document.createElement('div');
    box.id = 'i18n-notice';
    box.className = 'notice';
    box.setAttribute('role', 'status');
    // Shown only when a language file failed to load, so it cannot come from JSON.
    box.textContent = 'Could not load this language. Showing the default text.';
    document.body.appendChild(box);
    window.setTimeout(function () { box.remove(); }, 6000);
  }

  function apply() {
    translate(document);
    applyMeta();
    markActiveButtons();
    updateLinks();
    syncUrl();
    for (var i = 0; i < listeners.length; i++) listeners[i](currentLang);
  }

  /* ---------- public API ---------- */

  function activate(lang) {
    var wanted = normalize(lang) || FALLBACK;
    var jobs = [loadDictionary(wanted)];
    if (wanted !== FALLBACK) jobs.push(loadDictionary(FALLBACK).catch(function () {}));
    return Promise.all(jobs).then(function () {
      currentLang = wanted;
    }).catch(function (err) {
      console.error('[i18n] Could not load "' + wanted + '.json":', err);
      showLoadNotice();
      // Stay on the previous language; the HTML still holds English text.
    }).then(function () {
      apply();
      return currentLang;
    });
  }

  function setLang(lang) {
    var code = normalize(lang);
    if (!code || code === currentLang) return Promise.resolve(currentLang);
    return activate(code).then(function (active) {
      if (active === code) saveLang(code);
      return active;
    });
  }

  function init() {
    return activate(urlLang() || storedLang() || browserLang() || FALLBACK);
  }

  window.I18N = {
    init: init,
    setLang: setLang,
    getLang: function () { return currentLang; },
    t: t,
    translate: translate,
    onChange: function (fn) { listeners.push(fn); },
    SUPPORTED: SUPPORTED,
    base: BASE
  };
})();
