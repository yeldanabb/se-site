/* theme-boot.js — runs in <head> before first paint.
 * Sets the saved (or system) theme so the page never flashes the wrong theme,
 * and adds the "js" class that lets CSS hide .reveal elements only when
 * JavaScript is actually running.
 */
(function () {
  'use strict';
  var root = document.documentElement;
  root.classList.add('js');
  var theme = 'light';
  try {
    var saved = window.localStorage.getItem('site-theme');
    if (saved === 'light' || saved === 'dark') {
      theme = saved;
    } else if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
      theme = 'dark';
    }
  } catch (e) {
    /* storage blocked: keep the light theme */
  }
  root.setAttribute('data-theme', theme);
})();
