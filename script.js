/* ===== Mobile menu ===== */
const burger = document.querySelector('.burger');
const nav = document.querySelector('.nav');

if (burger && nav) {
  burger.addEventListener('click', () => {
    nav.classList.toggle('open');
  });

  // Закрывать меню при клике на ссылку
  document.querySelectorAll('.nav a').forEach(link => {
    link.addEventListener('click', () => {
      nav.classList.remove('open');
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

if (form) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    if (errorBox) errorBox.style.display = 'none';

    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }

    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn ? submitBtn.textContent : '';
    if (submitBtn) {
      submitBtn.disabled = true;
      submitBtn.textContent = 'Отправляю…';
    }

    const data = Object.fromEntries(new FormData(form).entries());
    const emailLike = /^\S+@\S+\.\S+$/.test((data.email || '').trim());

    try {
      const response = await fetch(FORM_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({
          ...data,
          _subject: 'Заявка с сайта denis-davidov.ru',
          _replyto: emailLike ? data.email.trim() : undefined,
          _template: 'table',
          _captcha: 'false'
        })
      });

      const result = await response.json().catch(() => ({}));
      if (!response.ok || result.success === 'false') {
        throw new Error(result.message || 'Ошибка отправки');
      }

      form.style.display = 'none';
      success.style.display = 'block';
      form.reset();
    } catch (err) {
      if (errorBox) {
        errorBox.textContent = 'Не получилось отправить заявку. Напишите в Telegram @Denis_Davidov или на slim2001.88@mail.ru.';
        errorBox.style.display = 'block';
      }
    } finally {
      if (submitBtn) {
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
      }
    }
  });
}
