/* theme.js — light / dark theme toggle.
 * The first value is set in theme-boot.js (saved choice, else system preference).
 */
(function () {
  'use strict';

  var STORAGE_KEY = 'site-theme';

  function save(theme) {
    try {
      window.localStorage.setItem(STORAGE_KEY, theme);
    } catch (e) { /* non-fatal */ }
  }

  function apply(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    var key = theme === 'dark' ? 'theme.toLight' : 'theme.toDark';
    var buttons = document.querySelectorAll('[data-theme-toggle]');
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute('aria-pressed', theme === 'dark' ? 'true' : 'false');
      buttons[i].setAttribute('data-i18n-attr', 'aria-label:' + key + ';title:' + key);
      if (window.I18N) window.I18N.translate(buttons[i]);
    }
  }

  function init() {
    apply(document.documentElement.getAttribute('data-theme') || 'light');
    var buttons = document.querySelectorAll('[data-theme-toggle]');
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener('click', function () {
        var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
        apply(next);
        save(next);
      });
    }
  }

  window.Theme = { init: init, apply: apply };
})();
