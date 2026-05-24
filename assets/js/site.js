/* Site interactions: theme toggle, mobile nav, disclaimer acknowledgement */
(function () {
  'use strict';

  // ---------- Theme ----------
  var root = document.documentElement;
  var stored = null;
  var preferred = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  var initial = stored || preferred;
  root.setAttribute('data-theme', initial);

  function setTheme(t) {
    root.setAttribute('data-theme', t);
    document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
      btn.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
    });
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-theme-toggle]');
    if (!t) return;
    var current = root.getAttribute('data-theme');
    setTheme(current === 'dark' ? 'light' : 'dark');
  });

  // ---------- Mobile nav ----------
  document.addEventListener('click', function (e) {
    var toggle = e.target.closest('[data-nav-toggle]');
    if (toggle) {
      var list = document.querySelector('.nav__list');
      if (list) {
        var open = list.classList.toggle('is-open');
        toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      }
      return;
    }
    var navLink = e.target.closest('.nav__link');
    if (navLink) {
      var l = document.querySelector('.nav__list');
      if (l && l.classList.contains('is-open')) {
        l.classList.remove('is-open');
        var b = document.querySelector('[data-nav-toggle]');
        if (b) b.setAttribute('aria-expanded', 'false');
      }
    }
  });

  // ---------- Disclaimer acknowledgement (Bar Council–style first-visit modal) ----------
  var hasAck = false;

  var modal = document.querySelector('[data-disclaimer]');
  if (modal && !hasAck && !modal.hasAttribute('data-disabled')) {
    // Open on load
    requestAnimationFrame(function () { modal.classList.add('is-open'); });
    document.body.style.overflow = 'hidden';
  }

  document.addEventListener('click', function (e) {
    var agree = e.target.closest('[data-disclaimer-agree]');
    if (agree) {
      hasAck = true;
      var m = document.querySelector('[data-disclaimer]');
      if (m) m.classList.remove('is-open');
      document.body.style.overflow = '';
    }
    var open = e.target.closest('[data-disclaimer-open]');
    if (open) {
      e.preventDefault();
      var m2 = document.querySelector('[data-disclaimer]');
      if (m2) { m2.classList.add('is-open'); document.body.style.overflow = 'hidden'; }
    }
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      var m = document.querySelector('[data-disclaimer].is-open');
      if (m && m.hasAttribute('data-dismissable')) {
        m.classList.remove('is-open');
        document.body.style.overflow = '';
      }
    }
  });

  // ---------- Set current year ----------
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
