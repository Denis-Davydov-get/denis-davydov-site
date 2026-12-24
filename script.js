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

/* ===== Form handling ===== */
const form = document.getElementById('contactForm');
const success = document.getElementById('formSuccess');
const errorBox = document.getElementById('formError');

// FormSubmit.co — заявки приходят на почту, регистрация не нужна.
// При самой первой отправке FormSubmit пришлёт на почту письмо
// со ссылкой для активации формы — её нужно один раз нажать.
const FORM_ENDPOINT = 'https://formsubmit.co/ajax/slim2001.88@mail.ru';

// Защита от спама
const MIN_FILL_TIME = 3000;       // мс: быстрее человек форму не заполнит
const RATE_LIMIT_MS = 30000;      // мс: минимальная пауза между отправками
const MAX_LINKS_IN_MESSAGE = 1;   // максимум ссылок в сообщении

// Валидация
const NAME_RE = /^[А-Яа-яЁёA-Za-z][А-Яа-яЁёA-Za-z\s'\-]{1,59}$/;
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[A-Za-zА-Яа-яЁё]{2,}$/;
const TELEGRAM_RE = /^@?[A-Za-z][A-Za-z0-9_]{4,31}$/;
const URL_ALL_RE = /(?:https?:\/\/|www\.)\S+/gi;
const HAS_URL_RE = /(?:https?:\/\/|www\.)/i;

function normalize(value) {
  return (value || '').replace(/\s+/g, ' ').trim();
}

if (form) {
  const fields = {
    name: document.getElementById('formName'),
    email: document.getElementById('formEmail'),
    business: document.getElementById('formBusiness'),
    message: document.getElementById('formMessage')
  };

  const errors = {
    name: document.getElementById('errorName'),
    email: document.getElementById('errorEmail'),
    business: document.getElementById('errorBusiness'),
    message: document.getElementById('errorMessage'),
    captcha: document.getElementById('errorCaptcha')
  };

  const captchaInput = document.getElementById('formCaptcha');
  const captchaQuestion = document.getElementById('captchaQuestion');
  const captchaRefresh = document.getElementById('captchaRefresh');
  const submitBtn = form.querySelector('button[type="submit"]');
  const formLoadedAt = Date.now();
  let captchaAnswer = null;

  const consentInput = document.getElementById('formConsent');
  const crossBorderInput = document.getElementById('formCrossBorder');
  const consentError = document.getElementById('errorConsent');
  const crossBorderError = document.getElementById('errorCrossBorder');

  /* ----- Капча ----- */
  function newCaptcha() {
    const a = 2 + Math.floor(Math.random() * 8); // 2..9
    const b = 2 + Math.floor(Math.random() * 8); // 2..9
    captchaAnswer = a + b;
    if (captchaQuestion) captchaQuestion.textContent = a + ' + ' + b + ' = ?';
    if (captchaInput) captchaInput.value = '';
  }

  if (captchaRefresh) {
    captchaRefresh.addEventListener('click', () => {
      newCaptcha();
      setError('captcha', '');
      if (captchaInput) captchaInput.focus();
    });
  }
  newCaptcha();

  /* ----- Ошибки полей ----- */
  function setError(field, message) {
    const errorEl = errors[field];
    if (errorEl) errorEl.textContent = message;

    const input = field === 'captcha' ? captchaInput : fields[field];
    if (input) {
      input.classList.toggle('form__input--invalid', Boolean(message));
      if (message) input.setAttribute('aria-invalid', 'true');
      else input.removeAttribute('aria-invalid');
    }
  }

  function showFormError(message) {
    if (errorBox) {
      errorBox.textContent = message;
      errorBox.style.display = 'block';
    }
  }

  function setCheckError(input, errorEl, message) {
    if (errorEl) errorEl.textContent = message;
    if (input) {
      if (message) input.setAttribute('aria-invalid', 'true');
      else input.removeAttribute('aria-invalid');
    }
  }

  function clearAllErrors() {
    Object.keys(errors).forEach(key => setError(key, ''));
    setCheckError(consentInput, consentError, '');
    setCheckError(crossBorderInput, crossBorderError, '');
    if (errorBox) errorBox.style.display = 'none';
  }

  // Ошибка исчезает, как только пользователь начинает исправлять поле
  Object.keys(fields).forEach(key => {
    fields[key].addEventListener('input', () => setError(key, ''));
  });
  if (captchaInput) {
    captchaInput.addEventListener('input', () => setError('captcha', ''));
  }
  [consentInput, crossBorderInput].forEach(input => {
    if (!input) return;
    input.addEventListener('change', () => {
      const errorEl = input === consentInput ? consentError : crossBorderError;
      if (input.checked) setCheckError(input, errorEl, '');
    });
  });

  /* ----- Проверка данных ----- */
  function validate() {
    const result = { valid: true, firstInvalid: null, captchaInvalid: false };
    const mark = (field) => {
      result.valid = false;
      if (!result.firstInvalid) {
        result.firstInvalid = field === 'captcha' ? captchaInput : fields[field];
      }
    };

    const name = normalize(fields.name.value);
    const contact = normalize(fields.email.value);
    const business = normalize(fields.business.value);
    const message = normalize(fields.message.value);

    // Имя
    if (!name) {
      setError('name', 'Укажите имя.');
      mark('name');
    } else if (name.length < 2 || !NAME_RE.test(name)) {
      setError('name', 'Только буквы, пробел или дефис, от 2 до 60 символов.');
      mark('name');
    } else {
      setError('name', '');
    }

    // Email или Telegram
    if (!contact) {
      setError('email', 'Укажите email или Telegram.');
      mark('email');
    } else if (!EMAIL_RE.test(contact) && !TELEGRAM_RE.test(contact)) {
      setError('email', 'Корректный email (ivan@mail.ru) или Telegram-ник (@ivan).');
      mark('email');
    } else {
      setError('email', '');
    }

    // Сфера бизнеса
    if (!business) {
      setError('business', 'Укажите сферу бизнеса.');
      mark('business');
    } else if (business.length < 2 || business.length > 100) {
      setError('business', 'От 2 до 100 символов.');
      mark('business');
    } else if (HAS_URL_RE.test(business)) {
      setError('business', 'Ссылки в этом поле не нужны.');
      mark('business');
    } else {
      setError('business', '');
    }

    // Сообщение
    const links = message.match(URL_ALL_RE) || [];
    if (!message) {
      setError('message', 'Напишите пару слов о задаче.');
      mark('message');
    } else if (message.length < 10) {
      setError('message', 'Слишком коротко — минимум 10 символов.');
      mark('message');
    } else if (message.length > 2000) {
      setError('message', 'Слишком длинно — максимум 2000 символов.');
      mark('message');
    } else if (links.length > MAX_LINKS_IN_MESSAGE) {
      setError('message', 'В сообщении слишком много ссылок.');
      mark('message');
    } else {
      setError('message', '');
    }

    // Капча
    const captchaValue = (captchaInput.value || '').trim();
    if (!/^\d+$/.test(captchaValue)) {
      setError('captcha', 'Решите пример и введите ответ цифрами.');
      mark('captcha');
      result.captchaInvalid = true;
    } else if (Number(captchaValue) !== captchaAnswer) {
      setError('captcha', 'Неверный ответ. Попробуйте ещё раз.');
      mark('captcha');
      result.captchaInvalid = true;
    } else {
      setError('captcha', '');
    }

    // Согласие на обработку персональных данных
    if (consentInput) {
      if (!consentInput.checked) {
        setCheckError(consentInput, consentError, 'Отметьте согласие на обработку персональных данных.');
        result.valid = false;
        if (!result.firstInvalid) result.firstInvalid = consentInput;
      } else {
        setCheckError(consentInput, consentError, '');
      }
    }

    // Согласие на трансграничную передачу через FormSubmit (США)
    if (crossBorderInput) {
      if (!crossBorderInput.checked) {
        setCheckError(crossBorderInput, crossBorderError, 'Отметьте согласие на трансграничную передачу данных.');
        result.valid = false;
        if (!result.firstInvalid) result.firstInvalid = crossBorderInput;
      } else {
        setCheckError(crossBorderInput, crossBorderError, '');
      }
    }

    return result;
  }

  /* ----- Отправка ----- */
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    clearAllErrors();

    // 1. Ловушки для ботов: скрытые поля должны остаться пустыми
    const honey = form.querySelector('input[name="_honey"]');
    const trap = form.querySelector('input[name="website"]');
    if ((honey && honey.value.trim()) || (trap && trap.value.trim())) {
      showFormError('Проверка не пройдена. Обновите страницу и попробуйте ещё раз.');
      return;
    }

    // 2. Слишком быстрая отправка — так заполняет форму только бот
    if (Date.now() - formLoadedAt < MIN_FILL_TIME) {
      showFormError('Подождите пару секунд и отправьте заявку снова.');
      return;
    }

    // 3. Валидация полей и капчи
    const check = validate();
    if (!check.valid) {
      if (check.captchaInvalid) newCaptcha();
      if (check.firstInvalid) check.firstInvalid.focus();
      return;
    }

    // 4. Ограничение частоты отправок
    try {
      const last = Number(localStorage.getItem('dd_last_submit') || 0);
      if (Date.now() - last < RATE_LIMIT_MS) {
        showFormError('Заявка уже отправлялась. Повторите попытку через полминуты.');
        return;
      }
    } catch (_) { /* localStorage недоступен — пропускаем */ }

    const originalText = submitBtn ? submitBtn.textContent : '';
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = 'Отправляю…';
    }

    const data = Object.fromEntries(new FormData(form).entries());
    delete data._honey;
    delete data.website;
    delete data.consent;
    delete data.crossborder;

    const contact = normalize(data.email);
    const emailLike = EMAIL_RE.test(contact);

    try {
      const response = await fetch(FORM_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({
          name: normalize(data.name),
          email: contact,
          business: normalize(data.business),
          message: normalize(data.message),
          consent_pd: 'Да, редакция от 24.12.2026',
          consent_crossborder: 'Да, редакция от 24.12.2026',
          _subject: 'Заявка с сайта denis-davidov.ru',
          _replyto: emailLike ? contact : undefined,
          _template: 'table',
          _captcha: 'false'
        })
      });

      const result = await response.json().catch(() => ({}));
      if (!response.ok || result.success === 'false') {
        throw new Error(result.message || 'Ошибка отправки');
      }

      try {
        localStorage.setItem('dd_last_submit', String(Date.now()));
      } catch (_) { /* игнорируем */ }

      form.style.display = 'none';
      success.style.display = 'block';
      form.reset();
    } catch (err) {
      showFormError('Не получилось отправить заявку. Напишите в Telegram @Denis_Davidov или на slim2001.88@mail.ru.');
      newCaptcha();
    } finally {
      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
      }
    }
  });
}
