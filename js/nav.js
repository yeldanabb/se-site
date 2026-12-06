/* nav.js — hamburger menu for narrow screens (below 1100 px). */
(function () {
  'use strict';

  function init() {
    var toggle = document.querySelector('[data-nav-toggle]');
    var nav = document.getElementById('site-nav');
    if (!toggle || !nav) return;

    function setOpen(open) {
      nav.classList.toggle('is-open', open);
      toggle.classList.toggle('is-open', open);
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('data-i18n-attr', 'aria-label:' + (open ? 'nav.menuClose' : 'nav.menuOpen'));
      window.I18N.translate(toggle);
    }

    toggle.addEventListener('click', function () {
      setOpen(!nav.classList.contains('is-open'));
    });

    // Escape closes the menu and returns focus to the button.
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('is-open')) {
        setOpen(false);
        toggle.focus();
      }
    });

    // Reset when the window grows to the desktop layout.
    window.matchMedia('(min-width: 1100px)').addEventListener('change', function (e) {
      if (e.matches) setOpen(false);
    });

    // Close after following a link.
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setOpen(false);
    });
  }

  window.Nav = { init: init };
})();
