/* ===== Mobile menu ===== */
const burger = document.querySelector('.burger');
const nav = document.querySelector('.nav');

if (burger && nav) {
  burger.addEventListener('click', () => {
    const isOpen = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', String(isOpen));
  });

  // Закрывать меню при клике на ссылку
  document.querySelectorAll('.nav a').forEach(link => {
    link.addEventListener('click', () => {
      nav.classList.remove('open');
      burger.setAttribute('aria-expanded', 'false');
    });
  });
}

/* ===== Cookie consent + Yandex Metrika ===== */
(function initCookieConsent() {
  const STORAGE_KEY = 'dd_cookie_consent';
  const METRIKA_ID = 115221280;
  const banner = document.getElementById('cookieBanner');
  const acceptBtn = document.getElementById('cookieAccept');
  const declineBtn = document.getElementById('cookieDecline');

  function readChoice() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (_) {
      return null;
    }
  }

  function saveChoice(value) {
    try {
      localStorage.setItem(STORAGE_KEY, value);
    } catch (_) { /* localStorage недоступен — выбор не сохранится */ }
  }

  // Счётчик загружается только после явного согласия на аналитические cookie
  function loadMetrika() {
    if (window.__ddMetrikaLoaded) return;
    window.__ddMetrikaLoaded = true;

    (function (m, e, t, r, i, k, a) {
      m[i] = m[i] || function () { (m[i].a = m[i].a || []).push(arguments); };
      m[i].l = 1 * new Date();
      for (var j = 0; j < document.scripts.length; j++) {
        if (document.scripts[j].src === r) return;
      }
      k = e.createElement(t);
      a = e.getElementsByTagName(t)[0];
      k.async = 1;
      k.src = r;
      a.parentNode.insertBefore(k, a);
    })(window, document, 'script', 'https://mc.yandex.ru/metrika/tag.js?id=' + METRIKA_ID, 'ym');

    window.ym(METRIKA_ID, 'init', {
      ssr: true,
      webvisor: true,
      clickmap: true,
      ecommerce: 'dataLayer',
      referrer: document.referrer,
      url: location.href,
      accurateTrackBounce: true,
      trackLinks: true
    });
  }

  function showBanner() {
    if (banner) banner.hidden = false;
  }

  function hideBanner() {
    if (banner) banner.hidden = true;
  }

  const saved = readChoice();
  if (saved === 'accepted') {
    loadMetrika();
  } else if (saved !== 'declined') {
    showBanner();
  }

  if (acceptBtn) {
    acceptBtn.addEventListener('click', () => {
      saveChoice('accepted');
      hideBanner();
      loadMetrika();
    });
  }

  if (declineBtn) {
    declineBtn.addEventListener('click', () => {
      saveChoice('declined');
      hideBanner();
      // Если счётчик уже был запущен в этой сессии — перезагружаем страницу без него
      if (window.__ddMetrikaLoaded) window.location.reload();
    });
  }

  document.querySelectorAll('[data-cookie-reset]').forEach(btn => {
    btn.addEventListener('click', () => {
      try {
        localStorage.removeItem(STORAGE_KEY);
      } catch (_) { /* игнорируем */ }
      showBanner();
      if (acceptBtn) acceptBtn.focus();
    });
  });
})();
