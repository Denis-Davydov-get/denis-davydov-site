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

  function clearAllErrors() {
    Object.keys(errors).forEach(key => setError(key, ''));
    if (errorBox) errorBox.style.display = 'none';
  }

  // Ошибка исчезает, как только пользователь начинает исправлять поле
  Object.keys(fields).forEach(key => {
    fields[key].addEventListener('input', () => setError(key, ''));
  });
  if (captchaInput) {
    captchaInput.addEventListener('input', () => setError('captcha', ''));
  }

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
