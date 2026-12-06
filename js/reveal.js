/* reveal.js — reveal-on-scroll via IntersectionObserver.
 * CSS hides .reveal elements only while <html> has the "js" class and the
 * element is not yet .is-visible. Under prefers-reduced-motion, or without
 * IntersectionObserver, everything is shown immediately.
 */
(function () {
  'use strict';

  function showAll(items) {
    for (var i = 0; i < items.length; i++) items[i].classList.add('is-visible');
  }

  function init() {
    var items = document.querySelectorAll('.reveal');
    if (!items.length) return;

    var reduced = window.matchMedia &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduced || !('IntersectionObserver' in window)) {
      showAll(items);
      return;
    }

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

    for (var j = 0; j < items.length; j++) observer.observe(items[j]);
  }

  window.Reveal = { init: init, showAll: function () { showAll(document.querySelectorAll('.reveal')); } };
})();
