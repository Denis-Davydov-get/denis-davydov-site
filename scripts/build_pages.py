#!/usr/bin/env python3
"""Генератор внутренних страниц сайта denis-davidov.ru.

Запуск: python3 scripts/build_pages.py
Создаёт страницы услуг, кейсов, блога, правовые страницы, а также sitemap.xml.
"""

import json
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://denis-davidov.ru"
BRAND = "Денис Давыдов"
OWNER = "Давыдов Денис Викторович"
ROLE = "Специалист по контекстной рекламе и веб-аналитике"
CSS_VER = "20261224b"
PHONE = "+7 (916) 392-97-81"
PHONE_HREF = "+79163929781"
TELEGRAM = "https://t.me/Denis_Davidov"
MAX_URL = "https://max.ru/u/f9LHodD0cOLLtBESXksMmAedJFt0C240an_re54VNnUFjiUF-4t9OrdzYMI"
EMAIL = "slim2001.88@mail.ru"
LEGAL_UPDATED = "24 декабря 2026"
LEGAL_UPDATED_ISO = "2026-12-24"
METRIKA_ID = "115221280"
OPERATOR = "Давыдов Денис Викторович"
OPERATOR_STATUS = "физическое лицо"
OPERATOR_REGION = "Московская область, Российская Федерация"

LOGO_SVG = """<span class="logo__mark" aria-hidden="true">
  <svg viewBox="0 0 24 24" width="22" height="22" fill="none">
    <rect x="4" y="13" width="3.4" height="6" rx="1" fill="#93c5fd"/>
    <rect x="10.3" y="9" width="3.4" height="10" rx="1" fill="#dbeafe"/>
    <rect x="16.6" y="4" width="3.4" height="15" rx="1" fill="#ffffff"/>
    <circle cx="18.3" cy="4.6" r="1.9" fill="#fbbf24"/>
  </svg>
</span>"""

ARROW = """<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>"""
EXT_ARROW = """<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7"/><path d="M8 7h9v9"/></svg>"""

HEAD = Template("""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>$title</title>
  <meta name="description" content="$description">
  <meta name="theme-color" content="#eef2f7">
  <link rel="canonical" href="$canonical">

  <meta property="og:type" content="$og_type">
  <meta property="og:locale" content="ru_RU">
  <meta property="og:site_name" content="$brand">
  <meta property="og:title" content="$og_title">
  <meta property="og:description" content="$description">
  <meta property="og:url" content="$canonical">
  <meta property="og:image" content="$base/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:type" content="image/png">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="$og_title">
  <meta name="twitter:description" content="$description">
  <meta name="twitter:image" content="$base/og-image.png">

  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32x32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">

  <link rel="preload" href="/fonts/inter-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/style.css?v=$css_ver">

  $ld
</head>
<body>
$header

$body

$footer

  <div id="cookieBanner" class="cookie-banner" role="region" aria-label="Использование cookie" hidden>
    <div class="container cookie-banner__inner">
      <p class="cookie-banner__text">
        Сайт использует cookie и Яндекс Метрику, чтобы анализировать посещаемость и улучшать сайт. Аналитика загружается только с вашего согласия. <a href="/cookie/">Политика cookie</a> · <a href="/privacy/">Политика обработки ПД</a>
      </p>
      <div class="cookie-banner__actions">
        <button type="button" class="btn btn--primary btn--sm" id="cookieAccept">Принять всё</button>
        <button type="button" class="btn btn--outline btn--sm" id="cookieDecline">Только необходимые</button>
      </div>
    </div>
  </div>

  <script src="/script.js?v=$css_ver"></script>
</body>
</html>
""")


def header(active=""):
    def cls(key):
        return ' class="is-active"' if active == key else ""

    return f"""  <header class="header">
    <div class="container header__inner">
      <a href="/" class="logo" aria-label="{OWNER} — на главную">
        {LOGO_SVG}
        <span class="logo__text">
          <span class="logo__name">{BRAND}</span>
          <span class="logo__sub">Реклама · веб-аналитика</span>
        </span>
      </a>

      <nav class="nav" id="nav">
        <a href="/#portfolio"{cls("cases")}>Портфолио</a>
        <a href="/#about">Обо мне</a>
        <a href="/uslugi/"{cls("uslugi")}>Услуги</a>
        <a href="/#prices">Цены</a>
        <a href="/#certs">Сертификаты</a>
        <a href="/blog/"{cls("blog")}>Блог</a>
        <a href="/#contacts">Контакты</a>
      </nav>

      <div class="header__actions">
        <a href="tel:{PHONE_HREF}" class="header__phone">{PHONE}</a>
        <a href="/#contacts" class="btn btn--primary btn--sm header__cta">Связаться</a>
        <button class="burger" aria-label="Открыть меню" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>"""


def footer():
    return f"""  <footer class="footer">
    <div class="container footer__inner">
      <div class="footer__brand">
        <a href="/" class="logo logo--footer" aria-label="{OWNER} — наверх">
          {LOGO_SVG}
          <span class="logo__text">
            <span class="logo__name">{BRAND}</span>
            <span class="logo__sub">Реклама · веб-аналитика</span>
          </span>
        </a>
        <p>{OWNER} — контекстная реклама, веб-аналитика и портфолио проектов для B2B и B2C.</p>
      </div>
      <div class="footer__nav">
        <div class="footer__title">Разделы</div>
        <a href="/#portfolio">Портфолио</a>
        <a href="/cases/">Кейсы</a>
        <a href="/#about">Обо мне</a>
        <a href="/uslugi/">Услуги</a>
        <a href="/#prices">Цены</a>
        <a href="/#certs">Сертификаты</a>
        <a href="/blog/">Блог</a>
        <a href="/#contacts">Контакты</a>
      </div>
      <div class="footer__social">
        <div class="footer__title">Связь</div>
        <a href="{TELEGRAM}" target="_blank" rel="noopener">Telegram</a>
        <a href="{MAX_URL}" target="_blank" rel="noopener">MAX</a>
        <a href="https://github.com/Denis-Davydov-get" target="_blank" rel="noopener">GitHub</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
    <div class="container footer__bottom">
      <span>© 2026 {OWNER}</span>
      <span>denis-davidov.ru</span>
    </div>
    <div class="container footer__legal">
      <a href="/privacy/">Политика обработки персональных данных</a>
      <a href="/cookie/">Политика cookie</a>
      <button type="button" class="footer__link-btn" data-cookie-reset>Настройки cookie</button>
    </div>
  </footer>"""


def breadcrumbs(items):
    parts = []
    for i, (label, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{href}">{label}</a>')
        else:
            parts.append(f'<span aria-current="page">{label}</span>')
        if i < len(items) - 1:
            parts.append('<span class="breadcrumbs__sep">/</span>')
    return f'<nav class="breadcrumbs" aria-label="Хлебные крошки">{"".join(parts)}</nav>'


def ld_script(items):
    if not isinstance(items, list):
        items = [items]
    payload = items[0] if len(items) == 1 else {"@context": "https://schema.org", "@graph": items}
    if len(items) == 1:
        payload = {"@context": "https://schema.org", **items[0]}
    return '<script type="application/ld+json">\n' + json.dumps(payload, ensure_ascii=False, indent=2) + "\n</script>"


def breadcrumb_ld(items):
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label, "item": BASE + href}
            for i, (label, href) in enumerate(items)
            if href
        ],
    }


def faq_html(faq):
    items = []
    for q, a in faq:
        items.append(
            f"""        <details class="faq__item">
          <summary>{q}</summary>
          <div class="faq__answer"><p>{a}</p></div>
        </details>"""
        )
    return f"""      <div class="faq">
{chr(10).join(items)}
      </div>"""


def faq_ld(faq):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in faq
        ],
    }


def page_cta(title="Обсудим ваш проект?", text="Посмотрю рекламу, сайт и аналитику — покажу, где теряются заявки, и предложу план действий."):
    return f"""  <section class="section">
    <div class="container">
      <div class="page-cta">
        <div class="page-cta__text">
          <span class="eyebrow eyebrow--light">Следующий шаг</span>
          <h2>{title}</h2>
          <p>{text}</p>
        </div>
        <div class="page-cta__actions">
          <a href="/#contacts" class="btn btn--white">
            Обсудить проект
            {ARROW}
          </a>
          <a href="{TELEGRAM}" class="btn btn--outline-light" target="_blank" rel="noopener">Написать в Telegram</a>
        </div>
      </div>
    </div>
  </section>"""


def related_block(title, items):
    cards = []
    for href, label, desc in items:
        cards.append(
            f"""        <a class="related-card" href="{href}">
          <span class="related-card__title">{label}</span>
          <span class="related-card__desc">{desc}</span>
          <span class="related-card__arrow" aria-hidden="true">{EXT_ARROW}</span>
        </a>"""
        )
    return f"""      <div class="related">
        <h2 class="block-title">{title}</h2>
        <div class="related__grid">
{chr(10).join(cards)}
        </div>
      </div>"""


def render(path, title, description, body, ld_items, og_type="website", og_title=None):
    canonical = BASE + path
    html = HEAD.safe_substitute(
        title=title,
        description=description,
        canonical=canonical,
        og_type=og_type,
        og_title=og_title or title,
        brand=BRAND,
        base=BASE,
        css_ver=CSS_VER,
        ld=ld_script(ld_items),
        header=header(path.split("/")[1] if path.count("/") > 1 else ""),
        body=body,
        footer=footer(),
    )
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


# ---------------------------------------------------------------------------
# Услуги
# ---------------------------------------------------------------------------

SERVICES = {
    "nastrojka-yandex-direkta": {
        "title": "Настройка Яндекс Директа — от 35 000 ₽ | Денис Давыдов",
        "h1": "Настройка Яндекс Директа",
        "desc": "Настройка Яндекс Директа с нуля: семантика, структура кампаний, объявления, РСЯ, товарные кампании и цели в Метрике. Срок 7–14 дней, стоимость от 35 000 ₽.",
        "lead": "Запущу рекламу с нуля или пересоберу текущие кампании: соберу семантику, настрою поиск, РСЯ и товарные кампании, подключу цели в Метрике. На выходе — работающий аккаунт и понятный отчёт, а не набор «настроенных кнопок».",
        "price": "от 35 000 ₽",
        "price_note": "Срок — 7–14 рабочих дней. Рекламный бюджет оплачивается отдельно, напрямую в Яндекс. Ведение — от 25 000 ₽/мес.",
        "icon": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4" fill="currentColor" stroke="none"/>',
        "for_whom": [
            "Рекламы ещё нет — нужен запуск с нуля и понятный план.",
            "Запускали сами, но заявки дорогие — нужна пересборка кампаний.",
            "Работаете с подрядчиком, но нет прозрачности — нужен второй взгляд.",
            "Запускаете новое направление или сайт — нужен тест спроса.",
        ],
        "includes": [
            "Анализ ниши, конкурентов и спроса в Wordstat.",
            "Семантическое ядро с чисткой и кластеризацией.",
            "Структура аккаунта: кампании, группы, ключи, минус-слова.",
            "Объявления: заголовки, тексты, быстрые ссылки, уточнения.",
            "Креативы для РСЯ и ретаргетинга.",
            "Настройка поиска, РСЯ, товарных и динамических кампаний.",
            "Цели в Метрике, UTM-разметка, связка с CRM.",
            "Тестовый период и корректировка ставок.",
            "Отчёт и передача доступов.",
        ],
        "steps": [
            ("Бриф", "Обсуждаем бизнес, цели, бюджет, географию и ограничения."),
            ("Аудит и семантика", "Смотрю сайт и конкурентов, собираю ядро, оцениваю спрос."),
            ("Согласование", "Показываю структуру и прогноз, фиксируем объём работ."),
            ("Сборка", "Кампании, объявления, цели, разметка, связка с аналитикой."),
            ("Запуск", "Тестовый период, контроль заявок и корректировки."),
        ],
        "faq": [
            ("От чего зависит стоимость настройки?", "От количества кампаний, регионов, товаров, сложности сайта и аналитики. Точную смету называю после бесплатного разбора задачи."),
            ("Можно ли запустить за 3 дня?", "Да, если есть готовые материалы и простой проект. Но качественная семантика и структура обычно требуют 7–14 дней."),
            ("Нужен ли сайт для запуска?", "Да, хотя бы лендинг или квиз. Реклама должна вести на страницу, которая принимает заявку."),
            ("Какой бюджет нужен на тест?", "Обычно от 30–50 тыс. ₽ на 2–4 недели — зависит от ниши и конкуренции. Меньше бюджета — меньше данных для решений."),
            ("Кому принадлежат рекламные аккаунты?", "Вам. Настраиваю в вашем аккаунте и передаю все доступы."),
        ],
        "related": [
            ("/uslugi/vedenie-yandex-direkta/", "Ведение Яндекс Директа", "Еженедельная оптимизация и контроль бюджета."),
            ("/uslugi/audit-reklamy/", "Аудит рекламы и аналитики", "Найду слив бюджета и ошибки в настройках."),
            ("/uslugi/veb-analitika/", "Веб-аналитика", "Цели, события и отчёты, которым можно верить."),
        ],
    },
    "vedenie-yandex-direkta": {
        "title": "Ведение Яндекс Директа — от 25 000 ₽/мес | Денис Давыдов",
        "h1": "Ведение Яндекс Директа",
        "desc": "Ведение Яндекс Директа: чистка запросов, управление ставками и бюджетом, тесты объявлений, еженедельные отчёты. Стоимость от 25 000 ₽ в месяц.",
        "lead": "Беру кампании на сопровождение: каждую неделю чищу поисковые запросы, управляю ставками и бюджетом, тестирую объявления и показываю, как меняется стоимость заявки. Без «отчётов ради отчётов».",
        "price": "от 25 000 ₽/мес",
        "price_note": "Минимальный срок — 2–3 месяца: за 2–4 недели данные только накапливаются. Рекламный бюджет — отдельно.",
        "icon": '<path d="M4 20V4"/><path d="M4 20h16"/><path d="M8 16v-4"/><path d="M12 16V8"/><path d="M16 16v-7"/>',
        "for_whom": [
            "Кампании уже запущены, но стоимость заявки растёт.",
            "Нет времени самостоятельно вести рекламу.",
            "Подрядчик присылает отчёты, но не показывает детали.",
            "Нужен контроль бюджета и понятные действия каждую неделю.",
        ],
        "includes": [
            "Еженедельный аудит кампаний и поисковых запросов.",
            "Минус-слова и чистка мусорного трафика.",
            "Корректировки ставок, гео, времени и устройств.",
            "Перераспределение бюджета между кампаниями.",
            "Тесты объявлений и креативов.",
            "Ретаргетинг и работа с аудиториями.",
            "Рекомендации по сайту и посадочным страницам.",
            "Отчёт: заявки, CPL, ДРР, ROMI и список работ.",
        ],
        "steps": [
            ("Аудит", "Проверяю текущие кампании, аналитику и качество заявок."),
            ("План", "Фиксируем цели, KPI и приоритеты на месяц."),
            ("Работы", "Еженедельно оптимизирую кампании и тестирую гипотезы."),
            ("Отчёт", "Показываю динамику и решения; раз в месяц — подробный разбор."),
        ],
        "faq": [
            ("Можно вести кампании, настроенные другим специалистом?", "Да. Сначала провожу аудит, показываю слабые места и план работ."),
            ("Что если результаты не растут?", "Разбираем причины: семантика, посадочные, аналитика или сам канал. Если канал не подходит, скажу прямо."),
            ("Как быстро будет эффект?", "Первые выводы — через 2–4 недели, устойчивый результат — через 2–3 месяца."),
            ("Нужен ли доступ к сайту?", "Желательно: часть улучшений касается посадочных страниц и аналитики."),
            ("Как часто отчитываетесь?", "Еженедельно коротко и раз в месяц подробно, с цифрами и планом."),
        ],
        "related": [
            ("/uslugi/nastrojka-yandex-direkta/", "Настройка Яндекс Директа", "Запуск с нуля или пересборка кампаний."),
            ("/uslugi/audit-reklamy/", "Аудит рекламы и аналитики", "Проверка кампаний и отчётов перед изменениями."),
            ("/uslugi/skvoznaya-analitika/", "Сквозная аналитика", "Связка рекламы, CRM и продаж."),
        ],
    },
    "audit-reklamy": {
        "title": "Аудит рекламы и аналитики — от 15 000 ₽ | Денис Давыдов",
        "h1": "Аудит рекламы и аналитики",
        "desc": "Аудит Яндекс Директа, Метрики и CRM: найду слив бюджета, ошибки в целях и отчётах, дам план снижения CPL. Стоимость от 15 000 ₽, срок 5–7 дней.",
        "lead": "Разбираю кампании, Метрику и отчёты: показываю, где сливается бюджет, какие заявки теряются и что исправить в первую очередь. На выходе — понятный план действий с приоритетами.",
        "price": "от 15 000 ₽",
        "price_note": "Срок — 5–7 рабочих дней. Отчёт в Google Таблицах и созвон на 60 минут. Внедрение правок — отдельно.",
        "icon": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/><path d="M8 11l2 2 4-4"/>',
        "for_whom": [
            "Стоимость заявки растёт, а причины непонятны.",
            "Не доверяете отчётам текущего подрядчика.",
            "Планируете увеличить бюджет и хотите проверить базу.",
            "Запускаете новое направление и нужен независимый взгляд.",
        ],
        "includes": [
            "Структура аккаунта, семантика и минус-слова.",
            "Объявления, быстрые ссылки, уточнения и креативы.",
            "Ставки, бюджеты, гео, время и устройства.",
            "РСЯ, товарные кампании и ретаргетинг.",
            "Метрика: цели, события, ecommerce, фильтры, UTM.",
            "Сквозная аналитика и CRM: корректность этапов и источников.",
            "Конкурентный анализ и оценка потенциала.",
            "Отчёт: проблемы, приоритеты и ожидаемый эффект.",
        ],
        "steps": [
            ("Доступы", "Получаю read-only доступы к рекламе, аналитике и CRM."),
            ("Сбор данных", "Смотрю кампании, отчёты, цели и качество заявок."),
            ("Разбор", "Проверяю гипотезы, считаю потери и точки роста."),
            ("Отчёт", "Созвон, приоритеты и план внедрения."),
        ],
        "faq": [
            ("Какие доступы нужны?", "Read-only к Яндекс Директу и Метрике, при наличии — к CRM и Roistat."),
            ("Можно провести аудит по скриншотам?", "Можно, но глубина будет меньше: не увижу структуру аккаунта и историю изменений."),
            ("Что будет в отчёте?", "Таблица проблем с приоритетами, конкретные действия и прогноз эффекта."),
            ("Внедряете правки?", "Да, отдельной задачей или в рамках ведения."),
            ("Подойдёт ли аудит перед запуском?", "Да. Проверю сайт, аналитику и конкурентов до старта, чтобы не повторять чужие ошибки."),
        ],
        "related": [
            ("/uslugi/vedenie-yandex-direkta/", "Ведение Яндекс Директа", "Оптимизация кампаний после аудита."),
            ("/uslugi/veb-analitika/", "Веб-аналитика", "Настройка целей и событий с нуля."),
            ("/uslugi/skvoznaya-analitika/", "Сквозная аналитика", "Атрибуция заявок и продаж по каналам."),
        ],
    },
    "veb-analitika": {
        "title": "Веб-аналитика: Метрика, GA4, цели и отчёты — от 20 000 ₽ | Денис Давыдов",
        "h1": "Веб-аналитика",
        "desc": "Настройка веб-аналитики: Яндекс Метрика, GA4, цели, события, электронная коммерция, UTM и отчёты в Power BI. Стоимость от 20 000 ₽.",
        "lead": "Настраиваю аналитику так, чтобы было видно не «трафик», а заявки, продажи и источники. Цели, события, электронная коммерция, UTM и понятные отчёты для принятия решений.",
        "price": "от 20 000 ₽",
        "price_note": "Срок — 5–10 рабочих дней. Стоимость зависит от количества событий и сложности сайта.",
        "icon": '<path d="M4 20V4"/><path d="M4 20h16"/><path d="M8 16v-4"/><path d="M12 16V8"/><path d="M16 16v-7"/>',
        "for_whom": [
            "В Метрике нет целей или они настроены формально.",
            "Отчёты не сходятся с CRM и данными отдела продаж.",
            "Непонятно, какой канал приносит продажи, а какой — только клики.",
            "Нужен дашборд для собственника или руководителя.",
        ],
        "includes": [
            "Аудит текущей аналитики и сбора данных.",
            "ТЗ на события и цели под бизнес-модель.",
            "Настройка Яндекс Метрики или GA4.",
            "Электронная коммерция и ecommerce-события.",
            "UTM-разметка и контроль источников.",
            "Фильтры, сегменты и отчёты.",
            "Дашборд в Power BI.",
            "Инструкция и обучение работе с отчётами.",
        ],
        "steps": [
            ("Аудит", "Смотрю сайт, счётчики, цели и текущие отчёты."),
            ("ТЗ", "Описываю события и цели, согласуем список."),
            ("Настройка", "Метрика/GA4, события, ecommerce, UTM."),
            ("Проверка", "Тестирую события и сверяю данные с CRM."),
            ("Дашборд", "Собираю отчёт в Power BI и передаю инструкцию."),
        ],
        "faq": [
            ("Метрика или GA4?", "Для российского рынка чаще достаточно Метрики. GA4 — если есть зарубежный трафик или нужна интеграция с Google-сервисами. Можно настроить обе."),
            ("Нужен ли Google Tag Manager?", "Для сложных событий и нескольких счётчиков — да. Для простых целей можно обойтись без него."),
            ("Кто делает дашборд?", "Я, в Power BI. Передаю доступ и инструкцию по обновлению."),
            ("Проверяете ли корректность данных?", "Да, тестирую события и сверяю заявки с CRM."),
            ("Можно настроить без разработчика?", "Часть событий — да. Для сложных изменений на сайте нужен доступ к коду или CMS."),
        ],
        "related": [
            ("/uslugi/skvoznaya-analitika/", "Сквозная аналитика", "Связка рекламы, сайта и CRM."),
            ("/uslugi/audit-reklamy/", "Аудит рекламы и аналитики", "Проверка текущих кампаний и отчётов."),
            ("/blog/skvoznaya-analitika-roistat-amocrm/", "Как настроить сквозную аналитику", "Пошаговый разбор Roistat + amoCRM."),
        ],
    },
    "skvoznaya-analitika": {
        "title": "Сквозная аналитика и CRM: Roistat, amoCRM — от 30 000 ₽ | Денис Давыдов",
        "h1": "Сквозная аналитика и CRM",
        "desc": "Настройка сквозной аналитики Roistat + amoCRM/Битрикс24: коллтрекинг, UTM, атрибуция лидов, воронки и отчёты по продажам. Стоимость от 30 000 ₽.",
        "lead": "Собираю связку «реклама → сайт → CRM → продажа»: Roistat, коллтрекинг, amoCRM или Битрикс24. Видно, какой канал приносит не просто заявки, а деньги.",
        "price": "от 30 000 ₽",
        "price_note": "Срок — 2–4 недели. Лицензии Roistat и CRM оплачиваются отдельно.",
        "icon": '<path d="M10 13a5 5 0 0 0 7.07 0l2-2a5 5 0 0 0-7.07-7.07l-1.2 1.2"/><path d="M14 11a5 5 0 0 0-7.07 0l-2 2a5 5 0 0 0 7.07 7.07l1.2-1.2"/>',
        "for_whom": [
            "Несколько рекламных каналов, и непонятно, какой окупается.",
            "Есть отдел продаж, но заявки теряются между сайтом и CRM.",
            "Нужно считать ROMI и ДРР по каналам, а не по кликам.",
            "Хотите видеть воронку от заявки до оплаты.",
        ],
        "includes": [
            "Аудит текущих процессов и источников.",
            "Схема аналитики под ваш бизнес.",
            "Настройка Roistat и коллтрекинга.",
            "Интеграция сайта, рекламы и CRM.",
            "UTM-разметка и сквозная атрибуция.",
            "Воронки, этапы и причины отказов.",
            "Роботы и автоматизация в CRM.",
            "Обучение менеджеров и регламент работы.",
        ],
        "steps": [
            ("Бриф", "Разбираем бизнес-модель, каналы и процесс продаж."),
            ("Схема", "Проектирую поток данных от клика до сделки."),
            ("Настройка", "Roistat, коллтрекинг, сайт, реклама и CRM."),
            ("Тест", "Проверяю сквозную цепочку на тестовых заявках."),
            ("Запуск", "Включаем отчёты и обучаем команду."),
        ],
        "faq": [
            ("Обязателен ли Roistat?", "Нет. Можно собрать связку на Метрике и CRM, но сквозная атрибуция с Roistat точнее."),
            ("Сколько стоит лицензия?", "Зависит от трафика и тарифа. Помогу подобрать под ваш объём."),
            ("Какие CRM поддерживаете?", "amoCRM и Битрикс24. С другими — по договорённости."),
            ("Подойдёт ли малому бизнесу?", "Да, если есть поток заявок и отдел продаж, который эти заявки обрабатывает."),
            ("Что если менеджеры не заполняют CRM?", "Настраиваю обязательные поля и роботов, обучаю команду и даю регламент."),
        ],
        "related": [
            ("/uslugi/veb-analitika/", "Веб-аналитика", "Цели, события и отчёты на сайте."),
            ("/uslugi/vedenie-yandex-direkta/", "Ведение Яндекс Директа", "Оптимизация кампаний по данным CRM."),
            ("/blog/skvoznaya-analitika-roistat-amocrm/", "Настройка Roistat + amoCRM", "Пошаговая инструкция."),
        ],
    },
    "seo-prodvizhenie": {
        "title": "SEO-продвижение сайта — от 40 000 ₽/мес | Денис Давыдов",
        "h1": "SEO-продвижение сайта",
        "desc": "SEO-продвижение: технический аудит, семантическое ядро, оптимизация страниц, контент и ссылки. Прозрачные отчёты, без гарантий «топ-1 за месяц».",
        "lead": "Продвигаю сайт в Яндексе и Google: техническая оптимизация, семантическое ядро, контент и ссылки. Без обещаний «топ-1 за месяц» — с понятным планом и отчётами.",
        "price": "от 40 000 ₽/мес",
        "price_note": "Первые результаты — через 2–3 месяца, конкурентные запросы — 6–12 месяцев.",
        "icon": '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/>',
        "for_whom": [
            "Нужен стабильный трафик без постоянного роста рекламного бюджета.",
            "Сайт новый и ещё не имеет позиций.",
            "Есть блог или контент, который можно усилить.",
            "Хотите снизить зависимость от платной рекламы.",
        ],
        "includes": [
            "Технический аудит и исправление ошибок.",
            "Семантическое ядро и кластеризация.",
            "Структура сайта и перелинковка.",
            "Оптимизация title, description и заголовков.",
            "Контент-план и ТЗ на статьи.",
            "Внутренняя и внешняя оптимизация.",
            "Ссылочное продвижение.",
            "Отчёты по позициям и трафику.",
        ],
        "steps": [
            ("Аудит", "Проверяю техническую базу, контент и конкурентов."),
            ("Стратегия", "Собираю семантику и план работ на 3 месяца."),
            ("Работы", "Техника, страницы, контент и ссылки."),
            ("Отчёты", "Позиции, трафик и заявки — раз в месяц."),
        ],
        "faq": [
            ("Гарантируете топ?", "Нет. Гарантировать позиции нельзя: на выдачу влияют алгоритмы и конкуренты. Гарантирую прозрачные работы и отчёты."),
            ("Сколько стоит SEO?", "От 40 000 ₽/мес. Точная цена зависит от конкурентности, размера сайта и объёма контента."),
            ("Как быстро будет результат?", "Первые сдвиги по низкочастотным запросам — через 2–3 месяца. Конкурентные запросы — 6–12 месяцев."),
            ("Работаете с новыми сайтами?", "Да, но индексация и накопление доверия требуют времени."),
            ("Можно совмещать с Яндекс Директом?", "Да, это лучший сценарий: реклама даёт заявки сразу, SEO — стабильный трафик вдолгую."),
        ],
        "related": [
            ("/uslugi/veb-analitika/", "Веб-аналитика", "Чтобы видеть, какие запросы дают заявки."),
            ("/uslugi/nastrojka-yandex-direkta/", "Настройка Яндекс Директа", "Быстрые заявки, пока SEO набирает силу."),
            ("/cases/premium-furniture/", "Кейс: мебель", "Органический трафик +23% вместе с рекламой."),
        ],
    },
}


def service_page(slug, data):
    path = f"/uslugi/{slug}/"
    crumbs = [("Главная", "/"), ("Услуги", "/uslugi/"), (data["h1"], None)]
    for_whom = "".join(f"<li>{x}</li>" for x in data["for_whom"])
    includes = "".join(f"<li>{x}</li>" for x in data["includes"])
    steps = "".join(
        f"""        <div class="step">
          <span class="step__num">{i + 1:02d}</span>
          <h3>{title}</h3>
          <p>{text}</p>
        </div>"""
        for i, (title, text) in enumerate(data["steps"])
    )
    body = f"""  <section class="page-hero">
    <div class="container">
      {breadcrumbs(crumbs)}
      <div class="page-hero__grid">
        <div class="page-hero__main">
          <span class="eyebrow">Услуга</span>
          <h1 class="page-hero__title">{data["h1"]}</h1>
          <p class="page-hero__lead">{data["lead"]}</p>
          <div class="page-hero__actions">
            <a href="/#contacts" class="btn btn--primary">Обсудить проект {ARROW}</a>
            <a href="{TELEGRAM}" class="btn btn--outline" target="_blank" rel="noopener">Написать в Telegram</a>
          </div>
        </div>
        <aside class="page-hero__aside">
          <div class="price-box">
            <span class="price-box__label">Стоимость</span>
            <div class="price-box__value">{data["price"]}</div>
            <p class="price-box__note">{data["price_note"]}</p>
            <a href="/#contacts" class="btn btn--primary btn--full">Получить смету</a>
          </div>
        </aside>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="block-head">
        <span class="eyebrow">Кому подходит</span>
        <h2 class="block-title">Когда эта услуга нужна</h2>
      </div>
      <ul class="check-grid">
        {for_whom}
      </ul>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="block-head">
        <span class="eyebrow">Состав работ</span>
        <h2 class="block-title">Что входит</h2>
        <p class="block-subtitle">Объём фиксируем до старта — без «сюрпризов» в процессе.</p>
      </div>
      <ul class="check-grid check-grid--two">
        {includes}
      </ul>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="block-head">
        <span class="eyebrow">Процесс</span>
        <h2 class="block-title">Как проходит работа</h2>
      </div>
      <div class="steps">
        {steps}
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="block-head">
        <span class="eyebrow">Вопросы</span>
        <h2 class="block-title">Частые вопросы</h2>
      </div>
      {faq_html(data["faq"])}
    </div>
  </section>

{page_cta()}

  <section class="section">
    <div class="container">
{related_block("Смотрите также", data["related"])}
    </div>
  </section>"""

    ld = [
        {
            "@type": "Service",
            "name": data["h1"],
            "description": data["desc"],
            "url": BASE + path,
            "provider": {
                "@type": "Person",
                "name": OWNER,
                "jobTitle": ROLE,
                "url": BASE + "/",
            },
            "areaServed": {"@type": "Country", "name": "Россия"},
            "offers": {
                "@type": "Offer",
                "priceCurrency": "RUB",
                "price": "".join(ch for ch in data["price"] if ch.isdigit()) or "0",
                "url": BASE + path,
            },
        },
        breadcrumb_ld(crumbs),
        faq_ld(data["faq"]),
    ]
    return render(path, data["title"], data["desc"], body, ld, og_title=data["h1"])


# ---------------------------------------------------------------------------
# Статьи
# ---------------------------------------------------------------------------

ARTICLES = {
    "skolko-stoit-nastrojka-yandex-direkta": {
        "title": "Сколько стоит настройка Яндекс Директа в 2026 году — разбор цен | Денис Давыдов",
        "h1": "Сколько стоит настройка Яндекс Директа в 2026 году",
        "desc": "Разбираю цены на настройку Яндекс Директа: фрилансеры, агентства, что входит в стоимость и почему дешёвая настройка часто обходится дороже.",
        "lead": "«Настроить Директ за 5 000 ₽» и «настройка за 150 000 ₽» — это про разный объём работ. Разбираю, из чего складывается цена, какие диапазоны считать нормальными и как не переплатить.",
        "tag": "Цены",
        "minutes": 9,
        "date": "2026-12-21",
        "body": """<p>Стоимость настройки Яндекс Директа в 2026 году варьируется от 0 до 300 000 ₽ и выше. Разница не только в жадности подрядчиков: за одной цифрой может стоять 2 часа работы по шаблону, а за другой — две недели семантики, структуры, аналитики и тестов.</p>

<p>Ниже — честный разбор рынка, из чего складывается цена и на что смотреть, чтобы не купить «настройку» за 10 000 ₽, которая потом съест 100 000 ₽ бюджета.</p>

<h2 id="iz-chego">Из чего складывается стоимость</h2>

<p>Цена настройки — это стоимость времени специалиста плюс сложность проекта. В нормальной смете есть четыре блока:</p>

<ul>
  <li><strong>Подготовка:</strong> анализ ниши, конкурентов, спроса, сайта и текущей аналитики.</li>
  <li><strong>Семантика:</strong> сбор ядра, чистка, кластеризация, минус-слова.</li>
  <li><strong>Сборка:</strong> структура аккаунта, объявления, креативы, настройки кампаний.</li>
  <li><strong>Аналитика:</strong> цели в Метрике, UTM, связка с CRM, отчёт.</li>
</ul>

<p>Если в смете только «создание кампаний», а про семантику и аналитику ничего нет — это не настройка, а техническая сборка. Работать она может, но предсказуемо плохо.</p>

<h2 id="ranges">Рыночные диапазоны в 2026 году</h2>

<div class="table-wrap">
<table>
  <thead>
    <tr><th>Вариант</th><th>Цена</th><th>Что обычно входит</th></tr>
  </thead>
  <tbody>
    <tr><td>Самостоятельно</td><td>0 ₽ + ваше время</td><td>Шаблонные кампании, базовые ключи, без глубокой аналитики</td></tr>
    <tr><td>Начинающий фрилансер</td><td>10 000–25 000 ₽</td><td>Семантика, 1–2 кампании, простые объявления</td></tr>
    <tr><td>Опытный фрилансер</td><td>25 000–60 000 ₽</td><td>Ядро, структура, поиск + РСЯ, цели, отчёт</td></tr>
    <tr><td>Агентство</td><td>40 000–150 000 ₽</td><td>Команда, регламенты, аналитика, иногда продакшн креативов</td></tr>
    <tr><td>Сложный проект</td><td>150 000 ₽ и выше</td><td>Много регионов, товарка, фиды, интеграции, сквозная аналитика</td></tr>
    <tr><td>Ведение</td><td>15 000–60 000 ₽/мес</td><td>Оптимизация, чистка запросов, тесты, отчётность</td></tr>
  </tbody>
</table>
</div>

<p>Ориентир по рынку: адекватная настройка одного направления в Москве — <strong>35 000–60 000 ₽</strong>. Ведение — <strong>25 000–40 000 ₽/мес</strong> при бюджете до 300–500 тыс. ₽.</p>

<h2 id="chto-vliyaet">Что влияет на цену</h2>

<ul>
  <li><strong>Количество кампаний и регионов.</strong> Один город и один поиск — это один объём. Пять регионов и товарка — совсем другой.</li>
  <li><strong>Сложность сайта.</strong> Лендинг с одной формой проще, чем интернет-магазин с фильтрами и тысячами товаров.</li>
  <li><strong>Конкуренция.</strong> В страховании и недвижимости ставки выше, а тестов нужно больше.</li>
  <li><strong>Аналитика.</strong> Настроить цели в Метрике — не то же самое, что собрать сквозную аналитику с CRM.</li>
  <li><strong>Срочность.</strong> Запуск «вчера» обычно стоит дороже.</li>
</ul>

<h2 id="pochemu-deshevo">Почему дешёвая настройка часто дороже</h2>

<p>Настройка за 5 000–10 000 ₽ почти всегда означает одно из двух: шаблон без семантики или работу по вашему списку ключей без анализа. В обоих случаях бюджет начинает уходить на:</p>

<ul>
  <li>нецелевые запросы без минус-слов;</li>
  <li>широкое соответствие там, где нужен точный интент;</li>
  <li>РСЯ без ретаргетинга и аудиторий;</li>
  <li>объявления без быстрых ссылок и уточнений;</li>
  <li>отсутствие целей — и как следствие, оптимизацию «в клики».</li>
</ul>

<p>В итоге вы платите 10 000 ₽ за настройку и 100 000 ₽ за обучение на своих ошибках. Хорошая настройка стоит дороже, но обычно быстрее выходит в приемлемый CPL.</p>

<h2 id="kak-sekonomit">Как сэкономить без потери качества</h2>

<ol>
  <li><strong>Подготовьте сайт заранее.</strong> Понятный оффер, форма, цели в Метрике — это снимает часть работы со специалиста.</li>
  <li><strong>Начните с одного направления.</strong> Не запускайте сразу пять регионов и товарку: сначала поиск, потом масштабирование.</li>
  <li><strong>Заложите бюджет на тест.</strong> 30–50 тыс. ₽ на 2–4 недели — минимум, чтобы увидеть данные.</li>
  <li><strong>Не экономьте на аналитике.</strong> Без целей и CRM вы не поймёте, что работает, и будете оптимизировать вслепую.</li>
  <li><strong>Просите фиксированный объём.</strong> Понятная смета с составом работ дешевле, чем «разберёмся по ходу».</li>
</ol>

<h2 id="checklist">Чек-лист приёмки настройки</h2>

<ul class="checklist">
  <li>Семантика собрана и почищена, есть минус-слова.</li>
  <li>Кампании разделены по интенту и площадкам.</li>
  <li>В объявлениях есть быстрые ссылки и уточнения.</li>
  <li>Настроены цели в Метрике и UTM-разметка.</li>
  <li>Понятно, как читать отчёт и какие метрики смотреть.</li>
  <li>Доступы и аккаунты остались у вас.</li>
</ul>

<h2 id="itog">Итог</h2>

<p>Нормальная настройка Яндекс Директа в 2026 году — это 35 000–60 000 ₽ за одно направление и 7–14 дней работы. Если предлагают сильно дешевле, уточняйте, что именно входит: скорее всего, семантика и аналитика — нет.</p>

<p>Хотите понять, сколько будет стоить ваш проект? Посмотрю нишу, сайт и задачи — скажу вилку и что можно сделать на первом этапе.</p>""",
        "faq": [
            ("Можно ли настроить Директ бесплатно?", "Технически да — в интерфейсе Яндекса. Но без семантики, минус-слов и аналитики бюджет обычно расходуется неэффективно."),
            ("Почему цены у всех разные?", "Разный объём работ: кто-то собирает 50 ключей, кто-то — 5 000 с кластеризацией и аналитикой. Сравнивайте состав работ, а не только цифру."),
            ("Сколько стоит ведение после настройки?", "Обычно 15 000–60 000 ₽/мес. Зависит от бюджета, количества кампаний и объёма оптимизации."),
        ],
        "related": [
            ("/uslugi/nastrojka-yandex-direkta/", "Настройка Яндекс Директа", "Состав работ и стоимость от 35 000 ₽."),
            ("/blog/kak-snizit-cpl-v-yandex-direkte/", "Как снизить CPL", "12 приёмов, которые работают."),
            ("/uslugi/audit-reklamy/", "Аудит рекламы", "Проверка текущих кампаний и смет."),
        ],
    },
    "kak-snizit-cpl-v-yandex-direkte": {
        "title": "Как снизить CPL в Яндекс Директе: 12 рабочих приёмов | Денис Давыдов",
        "h1": "Как снизить CPL в Яндекс Директе: 12 приёмов",
        "desc": "Практические способы снизить стоимость заявки в Яндекс Директе: чистка запросов, минус-слова, ставки, объявления, ретаргетинг и работа с посадочными.",
        "lead": "CPL растёт не только из-за конкуренции. Чаще причина — мусорные запросы, слабые объявления и аналитика, которая считает не те действия. Вот 12 приёмов, которые дают эффект без увеличения бюджета.",
        "tag": "Директ",
        "minutes": 10,
        "date": "2026-12-21",
        "body": """<p>Стоимость заявки — это не только ставка. На CPL влияют семантика, объявления, посадочная страница и то, что вы считаете заявкой. Ниже — приёмы, которые я проверяю в первую очередь, когда в проекте «дорожают лиды».</p>

<h2 id="pravilnyj-cpl">Сначала — правильный CPL</h2>

<p>Прежде чем снижать цифру, убедитесь, что она вообще про бизнес. Если в цель записана отправка формы, а половина заявок — спам и «узнать цену», вы оптимизируете не то.</p>

<ul>
  <li>Проверьте цели в Метрике: форма, звонок, мессенджер, корзина.</li>
  <li>Сверьте заявки с CRM: сколько доходит до оплаты.</li>
  <li>Исключите тестовые и внутренние заявки.</li>
  <li>Считайте CPL по каналам и кампаниям, а не «в среднем по аккаунту».</li>
</ul>

<h2 id="priemy">12 приёмов, которые снижают CPL</h2>

<h3>1. Чистка поисковых запросов</h3>
<p>Раз в неделю просматривайте отчёт по поисковым запросам и добавляйте мусор в минус-слова. Это самый быстрый способ убрать трафик, который никогда не станет заявкой.</p>

<h3>2. Минус-слова на уровне кампаний и групп</h3>
<p>Общие минус-слова — на аккаунт, специфические — на группы. Не дублируйте всё подряд: важно не количество, а покрытие реальных запросов.</p>

<h3>3. Разделяйте поиск и РСЯ</h3>
<p>У поиска и РСЯ разная логика и разные ставки. Отдельные кампании позволяют управлять бюджетом и не смешивать показатели.</p>

<h3>4. Корректировки ставок по устройствам и гео</h3>
<p>Смотрите, где заявка дешевле: мобильные или десктоп, город или область. Корректировки дают эффект быстрее, чем ручное управление каждой ставкой.</p>

<h3>5. Время показов</h3>
<p>Если ночью заявки не обрабатываются, показы в это время — благотворительность. Отключите или снизьте ставки в часы без обработки.</p>

<h3>6. Объявления под интент</h3>
<p>Запрос «купить» и запрос «своими руками» — разные объявления и разные страницы. Релевантность повышает CTR и снижает цену клика.</p>

<h3>7. Быстрые ссылки и уточнения</h3>
<p>Они занимают больше места в объявлении и отсекают нецелевые клики. Добавьте цены, гарантии, сроки, города.</p>

<h3>8. Ретаргетинг на тёплую аудиторию</h3>
<p>Посетители сайта, смотревшие товары, бросившие корзину — обычно дешевле холодного трафика. Но не сжигайте аудиторию частыми показами.</p>

<h3>9. Товарные кампании и фиды</h3>
<p>Для интернет-магазина фид с актуальными ценами и наличием часто даёт CPL ниже, чем обычный поиск. Следите за качеством фида.</p>

<h3>10. Посадочная страница</h3>
<p>Даже идеальные объявления не спасут страницу без оффера, формы и скорости загрузки. Проверьте первый экран, УТП, отзывы и мобильную версию.</p>

<h3>11. Офлайн-конверсии</h3>
<p>Если заявка закрывается в CRM, передавайте статус сделки в Директ. Алгоритм начнёт оптимизироваться на продажи, а не на формы.</p>

<h3>12. Тесты, а не догадки</h3>
<p>Меняйте по одной гипотезе за раз и давайте кампании накопить данные. «Покрутили всё сразу» — худший способ понять, что сработало.</p>

<h2 id="chto-ne-rabotaet">Что не работает</h2>

<ul>
  <li><strong>Слепое понижение ставок.</strong> Можно потерять показы, но не снизить CPL.</li>
  <li><strong>Расширение семантики «чтобы было больше».</strong> Больше трафика — не значит больше заявок.</li>
  <li><strong>«Умные» кампании без контроля.</strong> Алгоритмы любят данные, но без минус-слов и целей могут оптимизироваться не туда.</li>
  <li><strong>Оптимизация на клики.</strong> CTR — не KPI, если клики не превращаются в заявки.</li>
</ul>

<h2 id="plan">План на две недели</h2>

<ol>
  <li><strong>День 1–2:</strong> проверить цели, CRM и корректность CPL.</li>
  <li><strong>День 3–4:</strong> выгрузить поисковые запросы, добавить минус-слова.</li>
  <li><strong>День 5–6:</strong> разделить поиск и РСЯ, проверить гео и время.</li>
  <li><strong>День 7–8:</strong> обновить объявления и быстрые ссылки.</li>
  <li><strong>День 9–10:</strong> настроить ретаргетинг и корректировки.</li>
  <li><strong>День 11–14:</strong> проверить посадочные и запустить один тест.</li>
</ol>

<h2 id="itog">Итог</h2>

<p>CPL снижается не одной «волшебной» настройкой, а дисциплиной: чистка запросов, релевантность, аналитика и тесты. Начните с первых трёх пунктов — обычно уже там находится заметная часть потерь.</p>""",
        "faq": [
            ("За сколько можно снизить CPL?", "Зависит от исходного состояния. Если в аккаунте не чистились запросы, снижение на 20–40% — реалистичный горизонт за 3–6 недель."),
            ("Нужно ли увеличивать бюджет, чтобы снизить CPL?", "Обычно нет. Сначала убирают нецелевой трафик и повышают релевантность, потом масштабируют."),
            ("Как часто чистить поисковые запросы?", "На активном проекте — раз в неделю. На небольшом — раз в 2 недели."),
        ],
        "related": [
            ("/uslugi/vedenie-yandex-direkta/", "Ведение Яндекс Директа", "Оптимизация кампаний каждую неделю."),
            ("/blog/skolko-stoit-nastrojka-yandex-direkta/", "Сколько стоит настройка", "Разбор цен и состава работ."),
            ("/uslugi/audit-reklamy/", "Аудит рекламы", "Найду причины роста CPL."),
        ],
    },
    "skvoznaya-analitika-roistat-amocrm": {
        "title": "Сквозная аналитика Roistat + amoCRM: пошаговая настройка | Денис Давыдов",
        "h1": "Сквозная аналитика Roistat + amoCRM: пошаговая настройка",
        "desc": "Как настроить сквозную аналитику с Roistat и amoCRM: цели, UTM, коллтрекинг, интеграция CRM, атрибуция и отчёты. Пошаговая инструкция и частые ошибки.",
        "lead": "Сквозная аналитика нужна, чтобы видеть не клики и заявки, а деньги по каналам. Разбираю настройку Roistat + amoCRM по шагам — от целей на сайте до отчёта по продажам.",
        "tag": "Аналитика",
        "minutes": 11,
        "date": "2026-12-21",
        "body": """<p>Сквозная аналитика отвечает на вопрос: «Какой канал принёс не заявку, а продажу?». Без неё реклама оптимизируется по формам, а отдел продаж живёт в своей реальности. Ниже — рабочая последовательность настройки Roistat + amoCRM.</p>

<h2 id="zachem">Зачем нужна сквозная аналитика</h2>

<ul>
  <li>Видно стоимость заявки и продажи по каждому каналу.</li>
  <li>Понятно, какие кампании приносят качественные лиды, а какие — мусор.</li>
  <li>Можно считать ROMI и ДРР, а не только CTR.</li>
  <li>Отдел продаж и маркетинг смотрят одни и те же цифры.</li>
</ul>

<h2 id="shema">Схема потока данных</h2>

<p>Клик по объявлению → сайт → форма или звонок → CRM → сделка → отчёт. На каждом этапе должен сохраняться источник. Если хотя бы одно звено теряет метку, сквозная аналитика превращается в обычную.</p>

<h2 id="shag-1">Шаг 1. Цели и события на сайте</h2>

<p>Определите, что считаете заявкой: форма, звонок, мессенджер, заказ обратного звонка. Настройте цели в Метрике или события в GA4. Для интернет-магазина добавьте ecommerce-события.</p>

<p>Проверка: отправьте тестовую заявку и убедитесь, что цель сработала, а данные попали в CRM.</p>

<h2 id="shag-2">Шаг 2. UTM-разметка</h2>

<p>Единый шаблон UTM для всех каналов: источник, канал, кампания, содержание. Без одинаковых правил Roistat не сможет корректно сгруппировать трафик.</p>

<ul>
  <li><code>utm_source</code> — yandex / google / vk;</li>
  <li><code>utm_medium</code> — cpc / retargeting;</li>
  <li><code>utm_campaign</code> — название кампании;</li>
  <li><code>utm_content</code> — объявление или креатив.</li>
</ul>

<h2 id="shag-3">Шаг 3. Настройка Roistat</h2>

<p>Добавьте проект, установите счётчик на сайт, подключите рекламные кабинеты. Проверьте, что визиты и источники определяются корректно.</p>

<p>Отдельно проверьте, что счётчик стоит на всех страницах, включая спасибо-страницу и лендинги.</p>

<h2 id="shag-4">Шаг 4. Коллтрекинг</h2>

<p>Если есть звонки, без коллтрекинга сквозная аналитика неполная. Подключите подмену номера и свяжите звонки с визитами. Проверьте запись и определение источника для тестового звонка.</p>

<h2 id="shag-5">Шаг 5. Интеграция с amoCRM</h2>

<p>Подключите Roistat к amoCRM, настройте передачу сделок и статусов. Убедитесь, что в сделке сохраняются UTM и источник визита.</p>

<p>Важно: менеджеры должны работать в CRM, а не в мессенджерах «мимо». Иначе аналитика будет знать только о заявках, но не о продажах.</p>

<h2 id="shag-6">Шаг 6. Воронка и этапы</h2>

<p>Приведите этапы сделки к реальному процессу продаж: новая заявка → квалификация → КП → договор → оплата. Не создавайте 20 этапов «для красоты» — аналитика должна читаться.</p>

<h2 id="shag-7">Шаг 7. Атрибуция</h2>

<p>Выберите модель атрибуции и зафиксируйте её. Для большинства проектов достаточно последнего источника, но если цикл длинный, смотрите также первый источник и многоканальные отчёты.</p>

<h2 id="shag-8">Шаг 8. Отчёты</h2>

<p>Минимальный набор:</p>

<ul>
  <li>заявки и продажи по каналам;</li>
  <li>CPL и стоимость продажи;</li>
  <li>ROMI и ДРР;</li>
  <li>конверсия из заявки в оплату;</li>
  <li>отчёт по менеджерам и причинам отказов.</li>
</ul>

<h2 id="shag-9">Шаг 9. Регламент</h2>

<p>Аналитика ломается не в момент настройки, а через месяц: меняются кампании, формы, этапы CRM. Закрепите ответственного, правило UTM и ежемесячную проверку целостности данных.</p>

<h2 id="oshibki">Частые ошибки</h2>

<ul>
  <li>Счётчик стоит не на всех страницах.</li>
  <li>Разные UTM в разных каналах.</li>
  <li>Менеджеры не заполняют этапы и суммы сделок.</li>
  <li>Цели настроены на клики, а не на заявки.</li>
  <li>Коллтрекинг подключён, но звонки не связаны с визитами.</li>
</ul>

<h2 id="itog">Что получите</h2>

<p>После настройки вы сможете ответить: сколько стоит заявка и продажа по каждому каналу, какие кампании приносят деньги, где теряются лиды и куда перераспределить бюджет. Это уже не «отчёт ради отчёта», а рабочий инструмент.</p>""",
        "faq": [
            ("Можно ли обойтись без Roistat?", "Можно связать Метрику и CRM, но сквозная атрибуция будет менее точной, особенно при звонках и длинном цикле."),
            ("Сколько занимает настройка?", "Обычно 2–4 недели: зависит от количества каналов, сайта и сложности CRM."),
            ("Что делать, если менеджеры не заполняют CRM?", "Настроить обязательные поля, роботов и обучение. Без этого сквозная аналитика будет неполной."),
        ],
        "related": [
            ("/uslugi/skvoznaya-analitika/", "Сквозная аналитика и CRM", "Настройка под ключ от 30 000 ₽."),
            ("/uslugi/veb-analitika/", "Веб-аналитика", "Цели и события на сайте."),
            ("/blog/kak-snizit-cpl-v-yandex-direkte/", "Как снизить CPL", "Что делать с данными после настройки."),
        ],
    },
}


def article_page(slug, data):
    path = f"/blog/{slug}/"
    crumbs = [("Главная", "/"), ("Блог", "/blog/"), (data["h1"], None)]
    body = f"""  <section class="page-hero page-hero--article">
    <div class="container">
      {breadcrumbs(crumbs)}
      <div class="article-head">
        <span class="eyebrow">Блог · {data["tag"]}</span>
        <h1 class="page-hero__title">{data["h1"]}</h1>
        <p class="page-hero__lead">{data["lead"]}</p>
        <div class="article-meta">
          <span>21 декабря 2026</span>
          <span>{data["minutes"]} мин чтения</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--article">
    <div class="container">
      <article class="prose">
{data["body"]}
      </article>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="block-head">
        <span class="eyebrow">Вопросы</span>
        <h2 class="block-title">Частые вопросы</h2>
      </div>
      {faq_html(data["faq"])}
    </div>
  </section>

{page_cta("Нужна помощь с настройкой?", "Посмотрю ваш проект и скажу, что можно улучшить в первую очередь.")}

  <section class="section">
    <div class="container">
{related_block("Читайте также", data["related"])}
    </div>
  </section>"""

    ld = [
        {
            "@type": "BlogPosting",
            "headline": data["h1"],
            "description": data["desc"],
            "datePublished": data["date"],
            "dateModified": data["date"],
            "inLanguage": "ru-RU",
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path},
            "author": {"@type": "Person", "name": OWNER, "url": BASE + "/"},
            "publisher": {
                "@type": "Person",
                "name": OWNER,
                "url": BASE + "/",
            },
        },
        breadcrumb_ld(crumbs),
        faq_ld(data["faq"]),
    ]
    return render(path, data["title"], data["desc"], body, ld, og_type="article", og_title=data["h1"])


# ---------------------------------------------------------------------------
# Кейс
# ---------------------------------------------------------------------------

def case_page():
    path = "/cases/premium-furniture/"
    crumbs = [("Главная", "/"), ("Кейсы", "/cases/"), ("Премиальная мебель", None)]
    body = f"""  <section class="page-hero">
    <div class="container">
      {breadcrumbs(crumbs)}
      <div class="article-head">
        <span class="eyebrow">Кейс · Премиальная мебель</span>
        <h1 class="page-hero__title">CPL −28%, ROMI +17% в премиальной мебели</h1>
        <p class="page-hero__lead">Как пересобрать Яндекс Директ, подключить сквозную аналитику и синхронизировать рекламу с SEO, чтобы заявки подешевели, а вклад каналов стал прозрачным.</p>
      </div>
      <div class="case-stats">
        <div class="case-stat">
          <span class="case-stat__value">−28%</span>
          <span class="case-stat__label">CPL в Яндекс Директе</span>
        </div>
        <div class="case-stat">
          <span class="case-stat__value">+17%</span>
          <span class="case-stat__label">ROMI</span>
        </div>
        <div class="case-stat">
          <span class="case-stat__value">+23%</span>
          <span class="case-stat__label">органический трафик</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--article">
    <div class="container">
      <article class="prose">
        <h2 id="kontekst">Контекст</h2>
        <p>Премиальная мебель — длинный цикл сделки, высокая конкуренция и дорогой клик. Заявка сама по себе ничего не значит: важно, сколько из них доходит до замера, расчёта и договора.</p>
        <p>Реклама работала, но стоимость заявки росла, а связать её с продажами было сложно: данные жили в Директе, Метрике и CRM отдельно.</p>

        <h2 id="zadacha">Задача</h2>
        <ul>
          <li>Снизить стоимость заявки без потери качества.</li>
          <li>Понять, какие кампании и запросы приносят реальные продажи.</li>
          <li>Связать рекламу, сайт и CRM в одну цепочку.</li>
          <li>Не потерять органический трафик при перестройке рекламы.</li>
        </ul>

        <h2 id="chto-sdelali">Что сделали</h2>
        <ol>
          <li><strong>Аудит кампаний.</strong> Проверили структуру, семантику, минус-слова, объявления и корректировки.</li>
          <li><strong>Пересборка семантики.</strong> Убрали нецелевые запросы, разделили кампании по интенту и площадкам.</li>
          <li><strong>Объявления под интент.</strong> Обновили заголовки, тексты, быстрые ссылки и уточнения.</li>
          <li><strong>РСЯ и ретаргетинг.</strong> Отделили сети от поиска, настроили аудитории и ограничения показов.</li>
          <li><strong>Сквозная аналитика.</strong> Внедрили Roistat + amoCRM: коллтрекинг, UTM, атрибуция лидов и сделок.</li>
          <li><strong>SEO-поддержка.</strong> Синхронизировали структуру и контент с рекламными кампаниями.</li>
        </ol>

        <h2 id="rezultat">Результат</h2>
        <ul>
          <li>CPL в Яндекс Директе снизился на <strong>28%</strong>.</li>
          <li>ROMI вырос на <strong>17%</strong>.</li>
          <li>Органический трафик вырос на <strong>23%</strong>.</li>
          <li>Появилась единая картина: канал → заявка → сделка → продажа.</li>
        </ul>

        <div class="callout">
          <strong>Что это дало в управлении.</strong> Бюджет начали перераспределять по данным CRM, а не по количеству кликов. Кампании, которые давали дешёвые, но нецелевые заявки, были остановлены.
        </div>

        <h2 id="vyvody">Выводы</h2>
        <ul>
          <li>Снижение CPL начинается с чистки трафика и релевантности, а не с понижения ставок.</li>
          <li>Без сквозной аналитики нельзя понять, какая заявка стала продажей.</li>
          <li>Реклама и SEO усиливают друг друга, если работают по одной структуре и семантике.</li>
        </ul>

        <p>Похожая задача? Посмотрю ваш проект и покажу, где сейчас теряются заявки и бюджет.</p>
      </article>
    </div>
  </section>

{page_cta("Хотите такие же цифры?", "Разберу рекламу, аналитику и сайт — покажу точки роста и план действий.")}

  <section class="section">
    <div class="container">
{related_block("Смотрите также", [
    ("/cases/", "Все кейсы", "Другие проекты и цифры."),
    ("/uslugi/skvoznaya-analitika/", "Сквозная аналитика и CRM", "Настройка Roistat + amoCRM."),
    ("/uslugi/vedenie-yandex-direkta/", "Ведение Яндекс Директа", "Еженедельная оптимизация кампаний."),
])}
    </div>
  </section>"""

    ld = [
        {
            "@type": "Article",
            "headline": "CPL −28%, ROMI +17% в премиальной мебели",
            "description": "Кейс: как пересобрать Яндекс Директ и подключить сквозную аналитику, чтобы снизить CPL на 28% и увеличить ROMI на 17%.",
            "datePublished": "2026-12-21",
            "dateModified": "2026-12-21",
            "author": {"@type": "Person", "name": OWNER, "url": BASE + "/"},
            "publisher": {"@type": "Person", "name": OWNER, "url": BASE + "/"},
            "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path},
        },
        breadcrumb_ld(crumbs),
    ]
    return render(path, "Кейс: CPL −28%, ROMI +17% в премиальной мебели | Денис Давыдов", "Как снизить CPL на 28% и увеличить ROMI на 17% в премиальной мебели: пересборка Директа, сквозная аналитика Roistat + amoCRM и SEO.", body, ld, og_type="article", og_title="Кейс: CPL −28%, ROMI +17%")


# ---------------------------------------------------------------------------
# Хабы
# ---------------------------------------------------------------------------

SERVICE_ICONS = {slug: data["icon"] for slug, data in SERVICES.items()}
SERVICE_ORDER = [
    "nastrojka-yandex-direkta",
    "vedenie-yandex-direkta",
    "audit-reklamy",
    "veb-analitika",
    "skvoznaya-analitika",
    "seo-prodvizhenie",
]
SERVICE_CARD_TEXT = {
    "nastrojka-yandex-direkta": "Запуск с нуля: семантика, структура, объявления, РСЯ, товарные кампании и цели в Метрике.",
    "vedenie-yandex-direkta": "Еженедельная оптимизация, чистка запросов, тесты объявлений и контроль бюджета.",
    "audit-reklamy": "Проверка кампаний, Метрики и CRM: где сливается бюджет и что исправлять первым.",
    "veb-analitika": "Метрика или GA4, цели, события, ecommerce, UTM и отчёты в Power BI.",
    "skvoznaya-analitika": "Roistat + amoCRM/Битрикс24: коллтрекинг, атрибуция, воронки и отчёты по продажам.",
    "seo-prodvizhenie": "Технический аудит, семантика, контент и ссылки: стабильный трафик вдолгую.",
}
SERVICE_PRICES = {
    "nastrojka-yandex-direkta": "от 35 000 ₽",
    "vedenie-yandex-direkta": "от 25 000 ₽/мес",
    "audit-reklamy": "от 15 000 ₽",
    "veb-analitika": "от 20 000 ₽",
    "skvoznaya-analitika": "от 30 000 ₽",
    "seo-prodvizhenie": "от 40 000 ₽/мес",
}


def services_hub():
    path = "/uslugi/"
    crumbs = [("Главная", "/"), ("Услуги", None)]
    cards = []
    for slug in SERVICE_ORDER:
        data = SERVICES[slug]
        cards.append(
            f"""        <a class="service-card service-card--link" href="/uslugi/{slug}/">
          <span class="icon-box" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{data["icon"]}</svg>
          </span>
          <h2 class="service-card__title">{data["h1"]}</h2>
          <p class="service-card__text">{SERVICE_CARD_TEXT[slug]}</p>
          <span class="service-card__foot">
            <span class="service-card__price">{SERVICE_PRICES[slug]}</span>
            <span class="service-card__more">Подробнее {EXT_ARROW}</span>
          </span>
        </a>"""
        )
    body = f"""  <section class="page-hero">
    <div class="container">
      {breadcrumbs(crumbs)}
      <div class="article-head">
        <span class="eyebrow">Услуги</span>
        <h1 class="page-hero__title">Контекстная реклама, аналитика и SEO</h1>
        <p class="page-hero__lead">Помогаю получать заявки дешевле и понимать, какие каналы приносят продажи. Выберите направление — на странице есть состав работ, сроки и стоимость.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="services__grid">
{chr(10).join(cards)}
      </div>
    </div>
  </section>

{page_cta()}

  <section class="section">
    <div class="container">
{related_block("Полезные материалы", [
    ("/cases/", "Кейсы с цифрами", "Реальные проекты и результаты."),
    ("/blog/", "Блог", "Статьи о Директе, аналитике и ценах."),
    ("/#prices", "Цены", "Ориентиры по стоимости услуг."),
])}
    </div>
  </section>"""
    ld = [breadcrumb_ld(crumbs)]
    return render(path, "Услуги — контекстная реклама, аналитика и SEO | Денис Давыдов", "Услуги по контекстной рекламе и аналитике: настройка и ведение Яндекс Директа, аудит, веб-аналитика, сквозная аналитика, SEO. Цены и состав работ.", body, ld)


def blog_hub():
    path = "/blog/"
    crumbs = [("Главная", "/"), ("Блог", None)]
    cards = []
    for slug, data in ARTICLES.items():
        cards.append(
            f"""        <a class="article-card" href="/blog/{slug}/">
          <span class="article-card__tag">{data["tag"]}</span>
          <h2 class="article-card__title">{data["h1"]}</h2>
          <p class="article-card__excerpt">{data["lead"]}</p>
          <span class="article-card__meta">21 декабря 2026 · {data["minutes"]} мин</span>
          <span class="article-card__more">Читать {EXT_ARROW}</span>
        </a>"""
        )
    body = f"""  <section class="page-hero">
    <div class="container">
      {breadcrumbs(crumbs)}
      <div class="article-head">
        <span class="eyebrow">Блог</span>
        <h1 class="page-hero__title">Блог о рекламе и аналитике</h1>
        <p class="page-hero__lead">Практические статьи о Яндекс Директе, стоимости заявки, веб-аналитике и сквозной аналитике. Без воды и «секретных кнопок».</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="article-grid">
{chr(10).join(cards)}
      </div>
    </div>
  </section>

{page_cta("Не нашли ответ?", "Напишите задачу — отвечу и подскажу, с чего начать.")}

  <section class="section">
    <div class="container">
{related_block("Услуги", [
    ("/uslugi/nastrojka-yandex-direkta/", "Настройка Яндекс Директа", "Запуск с нуля от 35 000 ₽."),
    ("/uslugi/vedenie-yandex-direkta/", "Ведение Яндекс Директа", "Оптимизация от 25 000 ₽/мес."),
    ("/uslugi/audit-reklamy/", "Аудит рекламы", "Проверка кампаний от 15 000 ₽."),
])}
    </div>
  </section>"""
    ld = [breadcrumb_ld(crumbs)]
    return render(path, "Блог о контекстной рекламе и аналитике | Денис Давыдов", "Статьи о Яндекс Директе, стоимости заявки, веб-аналитике и сквозной аналитике: практические разборы и чек-листы.", body, ld)


def cases_hub():
    path = "/cases/"
    crumbs = [("Главная", "/"), ("Кейсы", None)]
    body = f"""  <section class="page-hero">
    <div class="container">
      {breadcrumbs(crumbs)}
      <div class="article-head">
        <span class="eyebrow">Кейсы</span>
        <h1 class="page-hero__title">Кейсы с цифрами</h1>
        <p class="page-hero__lead">Реальные проекты: что сделали, какие метрики улучшили и что это дало бизнесу. Без «до/после» на словах — с конкретными цифрами.</p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="cases__grid">
        <a class="case-card case-card--link" href="/cases/premium-furniture/">
          <div class="case-card__top">
            <span class="tag">Премиальная мебель</span>
            <div class="case-card__metrics">
              <div class="metric"><span class="metric__value">−28%</span><span class="metric__label">CPL</span></div>
              <div class="metric"><span class="metric__value">+17%</span><span class="metric__label">ROMI</span></div>
            </div>
          </div>
          <h2 class="case-card__title">Снижение CPL и рост ROMI</h2>
          <p class="case-card__excerpt">Пересборка Директа, сквозная аналитика Roistat + amoCRM и синхронизация с SEO.</p>
          <span class="case-card__more">Смотреть кейс {EXT_ARROW}</span>
        </a>

        <article class="case-card">
          <div class="case-card__top">
            <span class="tag">Музыкальные инструменты</span>
            <div class="case-card__metrics">
              <div class="metric"><span class="metric__value">9%</span><span class="metric__label">ДРР при плане 11%</span></div>
              <div class="metric"><span class="metric__value">+70%</span><span class="metric__label">транзакций</span></div>
            </div>
          </div>
          <h2 class="case-card__title">Рост транзакций при том же бюджете</h2>
          <p class="case-card__excerpt">Поиск, РСЯ и товарные кампании в Директе и Google Ads.</p>
          <span class="case-card__more case-card__more--muted">Детали — по запросу</span>
        </article>

        <article class="case-card">
          <div class="case-card__top">
            <span class="tag">Одежда и обувь</span>
            <div class="case-card__metrics">
              <div class="metric"><span class="metric__value">+18%</span><span class="metric__label">CTR</span></div>
              <div class="metric"><span class="metric__value">KPI</span><span class="metric__label">выполнен в сезон</span></div>
            </div>
          </div>
          <h2 class="case-card__title">Рост CTR в конкурентной нише</h2>
          <p class="case-card__excerpt">ТЗ на креативы, медиапланирование и распределение бюджета.</p>
          <span class="case-card__more case-card__more--muted">Детали — по запросу</span>
        </article>

        <div class="case-card case-card--cta">
          <span class="tag tag--light">Бесплатный разбор</span>
          <h2 class="case-card__cta-title">Хотите такие же цифры?</h2>
          <p class="case-card__cta-text">Посмотрю рекламу, аналитику и сайт — покажу, где теряются заявки, и дам план действий.</p>
          <a href="/#contacts" class="btn btn--white">Обсудить проект {ARROW}</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
{related_block("Что ещё почитать", [
    ("/blog/skolko-stoit-nastrojka-yandex-direkta/", "Сколько стоит настройка Директа", "Разбор цен и состава работ."),
    ("/blog/kak-snizit-cpl-v-yandex-direkte/", "Как снизить CPL", "12 приёмов для кампаний."),
    ("/uslugi/audit-reklamy/", "Аудит рекламы", "Проверка кампаний и отчётов."),
])}
    </div>
  </section>"""
    ld = [breadcrumb_ld(crumbs)]
    return render(path, "Кейсы — результаты в контекстной рекламе и аналитике | Денис Давыдов", "Кейсы по контекстной рекламе и аналитике: снижение CPL, рост ROMI и транзакций. Цифры, решения и выводы.", body, ld)


# ---------------------------------------------------------------------------
# Правовые страницы (152-ФЗ, cookie, согласия)
# ---------------------------------------------------------------------------

def legal_page(path, title, description, h1, lead, crumbs, content):
    body = f"""  <section class="page-hero">
    <div class="container">
      {breadcrumbs(crumbs)}
      <div class="article-head">
        <span class="eyebrow">Правовая информация</span>
        <h1 class="page-hero__title">{h1}</h1>
        <p class="page-hero__lead">{lead}</p>
        <div class="article-meta">
          <span>Редакция от {LEGAL_UPDATED}</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--article">
    <div class="container">
      <article class="prose">
{content}
      </article>
    </div>
  </section>"""
    ld = [breadcrumb_ld(crumbs)]
    return render(path, title, description, body, ld)


def privacy_page():
    path = "/privacy/"
    crumbs = [("Главная", "/"), ("Политика обработки персональных данных", None)]
    content = f"""<p class="callout">Коротко: на сайте нет форм обратной связи, регистрации и подписок — персональные данные посетителей через сайт не собираются. Связаться со мной можно по контактам, указанным ниже. Яндекс Метрика загружается только после согласия на cookie.</p>

<h2 id="general">1. Общие положения</h2>
<p>1.1. Настоящая Политика в отношении обработки персональных данных (далее — Политика) определяет порядок обработки персональных данных и меры по обеспечению их безопасности, предпринимаемые оператором персональных данных (далее — Оператор).</p>
<p>1.2. Оператор — {OPERATOR} ({OPERATOR_STATUS}), место нахождения: {OPERATOR_REGION}. Контакты: email <a href="mailto:{EMAIL}">{EMAIL}</a>, телефон <a href="tel:{PHONE_HREF}">{PHONE}</a>, Telegram <a href="{TELEGRAM}" target="_blank" rel="noopener">@Denis_Davidov</a>, MAX <a href="{MAX_URL}" target="_blank" rel="noopener">написать в MAX</a>.</p>
<p>1.3. Политика разработана в соответствии с Федеральным законом от 27.07.2006 № 152-ФЗ «О персональных данных» (далее — Закон) с учётом изменений, вступивших в силу 1 сентября 2025 года, и иными нормативными правовыми актами Российской Федерации.</p>
<p>1.4. Политика применяется ко всей информации, которую Оператор получает о пользователях при использовании сайта <a href="https://denis-davidov.ru/">denis-davidov.ru</a> и <a href="https://www.denis-davidov.ru/">www.denis-davidov.ru</a> (далее — Сайт).</p>
<p>1.5. Сайт является персональной визиткой и портфолио Оператора. Политика опубликована в свободном доступе на Сайте в соответствии с частью 2 статьи 18.1 Закона.</p>

<h2 id="terms">2. Основные понятия</h2>
<ul>
  <li><strong>Персональные данные (ПД)</strong> — любая информация, относящаяся прямо или косвенно к определённому или определяемому физическому лицу.</li>
  <li><strong>Обработка ПД</strong> — любое действие или совокупность действий с ПД, включая сбор, запись, систематизацию, накопление, хранение, уточнение, извлечение, использование, передачу, обезличивание, блокирование, удаление и уничтожение.</li>
  <li><strong>Оператор</strong> — лицо, указанное в пункте 1.2 Политики, самостоятельно или совместно с другими лицами организующее и (или) осуществляющее обработку ПД.</li>
  <li><strong>Пользователь</strong> — любое лицо, посещающее Сайт.</li>
  <li><strong>Cookie</strong> — небольшие фрагменты данных, которые сохраняются в браузере и позволяют распознавать устройство или сохранять настройки.</li>
</ul>

<h2 id="data">3. Какие данные обрабатываются</h2>
<h3>3.1. Данные через сайт не собираются</h3>
<p>На Сайте нет форм обратной связи, регистрации, личных кабинетов, комментариев, подписок и иных элементов, через которые посетитель оставлял бы свои персональные данные. Сайт не запрашивает имя, телефон, email, адрес и другую информацию о посетителях.</p>
<h3>3.2. Данные, которые вы сообщаете по своей инициативе</h3>
<p>Если вы позвонили, написали на email, в Telegram или MAX, Оператор получает только те сведения, которые вы сообщили сами: имя или ник, контакт для ответа, текст сообщения, а также приложенные вами файлы и ссылки. Эти данные используются исключительно для ответа на обращение, обсуждения задачи и подготовки предложения. Просим не сообщать в переписке паспортные, платёжные и иные избыточные данные.</p>
<h3>3.3. Технические данные</h3>
<p>При посещении Сайта автоматически обрабатываются технические сведения HTTP-запроса: IP-адрес, сведения о браузере (user-agent), адрес запрошенной страницы, адрес предыдущей страницы (referer), дата и время запроса. Хостинг Сайта — GitHub Pages (GitHub, Inc., США) — получает эти данные при загрузке любой страницы. При согласии на аналитические cookie подключается Яндекс Метрика, которая обрабатывает IP-адрес, cookie, сведения о браузере и устройстве, источник перехода, просмотренные страницы, клики, прокрутку и перемещения курсора (Вебвизор). Такие данные могут относиться к персональным данным в соответствии с разъяснениями Роскомнадзора и используются для статистики и улучшения Сайта.</p>
<h3>3.4. Несовершеннолетние</h3>
<p>Сайт предназначен для делового общения и не адресован лицам младше 18 лет. Оператор не обрабатывает ПД несовершеннолетних намеренно.</p>

<h2 id="purposes">4. Цели обработки</h2>
<ul>
  <li>ответ на обращение, консультирование, обсуждение задачи и подготовка коммерческого предложения;</li>
  <li>заключение, исполнение и ведение договора (при его заключении), деловая переписка и бухгалтерский/налоговый учёт;</li>
  <li>обеспечение работоспособности и безопасности Сайта, предотвращение злоупотреблений;</li>
  <li>ведение статистики посещаемости, оценка удобства и улучшение Сайта с помощью Яндекс Метрики (включая Вебвизор) — только при вашем согласии на аналитические cookie;</li>
  <li>исполнение требований законодательства Российской Федерации.</li>
</ul>
<p>Оператор не использует данные для рекламных рассылок и не передаёт их третьим лицам в маркетинговых целях.</p>

<h2 id="bases">5. Правовые основания</h2>
<ul>
  <li>согласие субъекта персональных данных (пункт 1 части 1 статьи 6 Закона) — при обращении к Оператору и при подключении аналитических cookie;</li>
  <li>заключение и исполнение договора, стороной которого является субъект (пункт 5 части 1 статьи 6 Закона);</li>
  <li>осуществление прав и законных интересов Оператора (пункт 7 части 1 статьи 6 Закона) — для обеспечения безопасности Сайта;</li>
  <li>исполнение обязанностей, возложенных законодательством Российской Федерации (в том числе бухгалтерский и налоговый учёт, ответы на запросы уполномоченных органов).</li>
</ul>

<h2 id="processing">6. Порядок и условия обработки</h2>
<p>6.1. Обработка ПД, полученных при обращении, осуществляется смешанным способом (с использованием средств автоматизации и без них): сбор, запись, систематизация, накопление, хранение, уточнение, извлечение, использование, передача (предоставление, доступ), обезличивание, блокирование, удаление, уничтожение.</p>
<p>6.2. Для работы Сайта и связи используются следующие сервисы:</p>
<ul>
  <li><strong>GitHub Pages (GitHub, Inc., США)</strong> — хостинг статических страниц Сайта. Обрабатывает технические данные HTTP-запросов (IP-адрес, user-agent, запрошенный адрес, referer).</li>
  <li><strong>Яндекс Метрика (ООО «Яндекс», Российская Федерация)</strong> — сервис веб-аналитики. Подключается только после вашего согласия на аналитические cookie; обрабатывает IP-адрес, cookie, сведения о браузере и устройстве, действия на страницах (включая Вебвизор).</li>
  <li><strong>Почтовый сервис Mail.ru (Российская Федерация)</strong> — хранение и обработка входящей почты Оператора, включая письма по обращениям.</li>
  <li><strong>Мессенджеры Telegram и MAX</strong> — используются для переписки, если вы сами выбрали этот способ связи; обработка в них регулируется их собственными правилами.</li>
</ul>
<p>6.3. Перечень сервисов может уточняться при изменении состава Сайта; актуальная информация всегда указана в этой Политике и <a href="/cookie/">Политике cookie</a>.</p>
<p>6.4. Оператор принимает правовые, организационные и технические меры для защиты ПД от неправомерного доступа, уничтожения, изменения, блокирования, копирования и распространения (статьи 18.1 и 19 Закона): ограничение доступа, использование HTTPS и паролей, резервное копирование, минимизация собираемых данных.</p>
<p>6.5. Оператор не принимает решений, порождающих юридические последствия для пользователя, на основании исключительно автоматизированной обработки ПД.</p>
<p>6.6. Оператор не продаёт и не передаёт ПД третьим лицам, за исключением случаев, предусмотренных законом, и технических исполнителей, указанных в пункте 6.2.</p>

<h2 id="localization">7. Локализация и трансграничная передача</h2>
<p>7.1. ПД, полученные в переписке (Mail.ru, Telegram, MAX), и статистика Яндекс Метрики обрабатываются с использованием баз данных, находящихся на территории Российской Федерации.</p>
<p>7.2. Сайт размещён на хостинге <strong>GitHub Pages (GitHub, Inc., США)</strong>, поэтому технические данные запросов (IP-адрес, user-agent, адрес страницы, referer) передаются на территорию США при загрузке любой страницы Сайта. Это является трансграничной передачей данных; Оператор соблюдает требования статьи 12 Закона. Если вы не согласны с такой передачей, пожалуйста, не используйте Сайт и свяжитесь по телефону <a href="tel:{PHONE_HREF}">{PHONE}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a> или в Telegram <a href="{TELEGRAM}" target="_blank" rel="noopener">@Denis_Davidov</a>.</p>
<p>7.3. Сертификаты, портфолио-презентация и резюме размещены на Google Drive и открываются только по внешним ссылкам по вашему клику. Сайт не загружает их автоматически и не передаёт ваши ПД в Google; при переходе действуют правила Google. Шрифты Inter загружаются локально с Сайта, Google Fonts не используется.</p>

<h2 id="cookies">8. Cookie и веб-аналитика</h2>
<p>8.1. Сайт не использует рекламные cookie, пиксели соцсетей и сторонние рекламные сети. До нажатия «Принять всё» в баннере Яндекс Метрика не загружается и аналитические cookie не устанавливаются; в localStorage хранится только ваш выбор (<code>dd_cookie_consent</code>).</p>
<p>8.2. Подробный перечень cookie и localStorage, сроки и способы отзыва согласия приведены в <a href="/cookie/">Политике использования файлов cookie</a>. Изменить или отозвать выбор можно в любой момент кнопкой «Настройки cookie» в нижней части Сайта.</p>

<h2 id="retention">9. Сроки хранения</h2>
<p>9.1. ПД, полученные из обращений, хранятся до достижения целей обработки либо до отзыва согласия, но не дольше 3 лет с момента последнего взаимодействия, если более длительный срок не установлен договором или законодательством Российской Федерации. Документы, связанные с исполнением договора, хранятся в течение сроков, установленных законодательством (в том числе для бухгалтерского и налогового учёта).</p>
<p>9.2. При отзыве согласия Оператор прекращает обработку и уничтожает ПД в течение 30 дней с даты поступления отзыва, если иное не предусмотрено договором или законом (часть 5 статьи 21 Закона).</p>
<p>9.3. Сроки хранения cookie и localStorage указаны в <a href="/cookie/">Политике cookie</a>.</p>

<h2 id="rights">10. Права пользователя</h2>
<p>Вы имеете право:</p>
<ul>
  <li>получать сведения о наличии и содержании обработки ваших ПД, знакомиться с ними;</li>
  <li>требовать уточнения, блокирования или уничтожения ПД, если они неполные, устаревшие, неточные, незаконно полученные или не являются необходимыми для заявленной цели;</li>
  <li>отозвать согласие на обработку ПД в любой момент;</li>
  <li>обжаловать действия или бездействие Оператора в Роскомнадзоре (rkn.gov.ru) или в суде.</li>
</ul>
<p>10.1. Для реализации прав направьте обращение на email <a href="mailto:{EMAIL}">{EMAIL}</a> с темой «Персональные данные» или в Telegram <a href="{TELEGRAM}" target="_blank" rel="noopener">@Denis_Davidov</a>. В обращении укажите имя, контакт для ответа и суть требования. Оператор отвечает в срок, не превышающий 10 рабочих дней с даты получения обращения (статья 20 Закона), и может запросить сведения для идентификации заявителя.</p>
<p>10.2. Отзыв согласия не влияет на обработку, осуществляемую по иным законным основаниям (например, для исполнения заключённого договора или требований закона).</p>

<h2 id="changes">11. Изменение Политики</h2>
<p>11.1. Оператор вправе изменять Политику. Новая редакция действует с момента её размещения на этой странице, если иное не указано в новой редакции. Дата редакции указана в начале страницы.</p>
<p>11.2. Действующая редакция всегда доступна по адресу <a href="/privacy/">denis-davidov.ru/privacy/</a>. Рекомендуем периодически проверять эту страницу.</p>

<h2 id="contacts">12. Контакты Оператора</h2>
<ul>
  <li><strong>Оператор:</strong> {OPERATOR} ({OPERATOR_STATUS})</li>
  <li><strong>Регион:</strong> {OPERATOR_REGION}</li>
  <li><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
  <li><strong>Телефон:</strong> <a href="tel:{PHONE_HREF}">{PHONE}</a></li>
  <li><strong>Telegram:</strong> <a href="{TELEGRAM}" target="_blank" rel="noopener">@Denis_Davidov</a></li>
  <li><strong>MAX:</strong> <a href="{MAX_URL}" target="_blank" rel="noopener">написать в MAX</a></li>
</ul>
<p>Связанные документы: <a href="/cookie/">Политика использования cookie</a>.</p>"""
    return legal_page(
        path,
        "Политика обработки персональных данных | Денис Давыдов",
        "Как оператор сайта denis-davidov.ru обрабатывает данные: на сайте нет форм обратной связи, персональные данные через сайт не собираются, Яндекс Метрика подключается только после согласия.",
        "Политика в отношении обработки персональных данных",
        "Документ описывает, какие данные и в каких случаях обрабатываются на сайте denis-davidov.ru, а также как вы можете управлять своими данными.",
        crumbs,
        content,
    )


def cookie_page():
    path = "/cookie/"
    crumbs = [("Главная", "/"), ("Политика использования cookie", None)]
    content = f"""<p class="callout">Аналитические cookie и Яндекс Метрика подключаются только после нажатия «Принять всё» в баннере. До этого сайт не устанавливает аналитические cookie и не отправляет данные в Метрику. Форм обратной связи и сбора персональных данных через сайт нет.</p>

<h2 id="what">1. Что такое cookie и localStorage</h2>
<p>Cookie — небольшие файлы, которые сайт сохраняет в браузере. Локальное хранилище (localStorage) — встроенное в браузер хранилище данных, которое не передаётся серверу автоматически. Сайт не использует рекламные cookie, пиксели соцсетей и сторонние рекламные сети.</p>

<h2 id="list">2. Какие технологии используются</h2>
<div class="table-wrap">
<table>
  <thead>
    <tr><th>Название</th><th>Тип и владелец</th><th>Назначение</th><th>Срок</th></tr>
  </thead>
  <tbody>
    <tr><td><code>dd_cookie_consent</code></td><td>localStorage, сайт</td><td>Запоминает ваш выбор («Принять всё» или «Только необходимые»), чтобы не показывать баннер каждый раз</td><td>До очистки данных сайта в браузере</td></tr>
    <tr><td><code>_ym_uid</code>, <code>_ym_d</code>, <code>_ym_isad</code>, <code>_ym_visorc</code> и др.</td><td>Cookie, Яндекс Метрика (ООО «Яндекс», Российская Федерация)</td><td>Статистика посещаемости, оценка удобства сайта, карта кликов и Вебвизор. Загружается только после согласия</td><td>До 1 года (по правилам Яндекса)</td></tr>
  </tbody>
</table>
</div>
<p>Сайт не использует Google Analytics, Google Fonts, рекламные пиксели и иные сторонние счётчики. Шрифты Inter загружаются с самого сайта.</p>

<h2 id="metrika">3. Яндекс Метрика и Вебвизор</h2>
<p>Для анализа посещаемости используется счётчик Яндекс Метрики № {METRIKA_ID} с включёнными картой кликов и Вебвизором. Метрика обрабатывает IP-адрес, cookie, сведения о браузере и устройстве, источник перехода, просмотренные страницы, клики, прокрутку и перемещения курсора. Эти данные используются для статистики и улучшения сайта.</p>
<p>Поскольку на сайте нет форм обратной связи, данные посетителей через формы в Метрику не попадают.</p>
<p>Подробнее об обработке данных Яндексом — в документации и политике ООО «Яндекс» на сайте yandex.ru.</p>

<h2 id="manage">4. Как изменить или отозвать согласие</h2>
<p>Нажмите кнопку «Настройки cookie» в нижней части любой страницы сайта или кнопку ниже — появится баннер, в котором можно выбрать «Принять всё» или «Только необходимые».</p>
<p><button type="button" class="btn btn--outline" data-cookie-reset>Настройки cookie</button></p>
<ul>
  <li><strong>«Принять всё»</strong> — загружается Яндекс Метрика, устанавливаются аналитические cookie.</li>
  <li><strong>«Только необходимые»</strong> — Метрика не загружается; остаётся только localStorage-запись выбора.</li>
  <li>Если вы ранее приняли cookie и затем отказались, страница перезагрузится, чтобы счётчик не продолжал работу в текущей сессии.</li>
  <li>Ранее установленные cookie Метрики можно удалить в настройках браузера. Также можно запретить cookie для сайта в браузере или использовать режим приватного просмотра.</li>
</ul>
<p>Повторный выбор можно сделать в любой момент; он сохраняется в localStorage вашего браузера и не передаётся на сервер.</p>

<h2 id="terms">5. Срок действия и изменения политики</h2>
<p>Политика cookie действует с момента публикации; её актуальная редакция всегда доступна на этой странице. При изменении состава сервисов или cookie Политика обновляется, дата редакции указана в начале страницы.</p>

<h2 id="contacts">6. Контакты</h2>
<p>Вопросы по обработке персональных данных и cookie: <a href="mailto:{EMAIL}">{EMAIL}</a>, Telegram <a href="{TELEGRAM}" target="_blank" rel="noopener">@Denis_Davidov</a>, телефон <a href="tel:{PHONE_HREF}">{PHONE}</a>.</p>
<p>Связанные документы: <a href="/privacy/">Политика обработки персональных данных</a>.</p>"""
    return legal_page(
        path,
        "Политика использования cookie | Денис Давыдов",
        "Какие cookie, localStorage и Яндекс Метрику использует сайт denis-davidov.ru, зачем они нужны и как отозвать или изменить согласие.",
        "Политика использования файлов cookie",
        "Какие cookie и локальное хранилище использует сайт, зачем нужна Яндекс Метрика и как отозвать или изменить согласие.",
        crumbs,
        content,
    )


# ---------------------------------------------------------------------------
# Sitemap
# ---------------------------------------------------------------------------

def sitemap():
    urls = [
        ("/", "1.0", "monthly"),
        ("/uslugi/", "0.9", "monthly"),
        *[(f"/uslugi/{s}/", "0.8", "monthly") for s in SERVICE_ORDER],
        ("/cases/", "0.9", "monthly"),
        ("/cases/premium-furniture/", "0.7", "monthly"),
        ("/blog/", "0.9", "weekly"),
        *[(f"/blog/{s}/", "0.8", "monthly") for s in ARTICLES],
        ("/privacy/", "0.3", "monthly"),
        ("/cookie/", "0.3", "monthly"),
    ]
    items = "\n".join(
        f"""  <url>
    <loc>{BASE}{path}</loc>
    <lastmod>{LEGAL_UPDATED_ISO}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>"""
        for path, prio, freq in urls
    )
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{items}
</urlset>
"""
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")


def main():
    created = []
    for slug, data in SERVICES.items():
        created.append(service_page(slug, data))
    created.append(services_hub())
    for slug, data in ARTICLES.items():
        created.append(article_page(slug, data))
    created.append(blog_hub())
    created.append(cases_hub())
    created.append(case_page())
    created.append(privacy_page())
    created.append(cookie_page())
    sitemap()
    for p in created:
        print(p.relative_to(ROOT))
    print("sitemap.xml")


if __name__ == "__main__":
    main()
