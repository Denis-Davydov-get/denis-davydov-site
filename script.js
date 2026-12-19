/* ===== Mobile menu ===== */
const burger = document.querySelector('.burger');
const nav = document.querySelector('.nav');

burger.addEventListener('click', () => {
  nav.classList.toggle('open');
});

// Закрывать меню при клике на ссылку
document.querySelectorAll('.nav a').forEach(link => {
  link.addEventListener('click', () => {
    nav.classList.remove('open');
  });
});

/* ===== Form handling ===== */
const form = document.getElementById('contactForm');
const success = document.getElementById('formSuccess');

form.addEventListener('submit', async (e) => {
  e.preventDefault();

  const formData = new FormData(form);

  // Куда отправлять заявку.
  // Вариант A: Formspree (бесплатно, без бэкенда). Замени ACTION на свой Formspree endpoint.
  // const action = 'https://formspree.io/f/ВАШ_ID';
  // fetch(action, { method: 'POST', body: formData, headers: { 'Accept': 'application/json' } })

  // Вариант B: показываем сообщение об успехе локально (заглушка).
  // В продакшене подключите Formspree, Getform или свой бэкенд.
  form.style.display = 'none';
  success.style.display = 'block';
  form.reset();
});