"""Новогодняя акция: собирает блок акции из ОДНОГО шаблона в три места.

  * главная (index.html) — между маркерами <!-- promo:new-year:start/end -->;
  * /novyj-god/ — отдельная страница акции (тот же блок, заголовок h1);
  * /novyj-god/usloviya/ — полные условия.

Цифры (места, даты) на страницах подставляет promo.js из promo-config.js,
поэтому после смены настроек пересобирать ничего не нужно.

Запуск из корня репозитория:  python3 _notes/promo/build.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)

about = open('about/index.html', encoding='utf-8').read()
DECOR = re.search(r'<div aria-hidden="true" class="math-decor-layer">.*?</div>', about, re.S).group(0)
HEADER = re.search(r'<header class="header">.*?</header>', about, re.S).group(0)
FOOTER = re.search(r'<footer class="footer">.*?</footer>', about, re.S).group(0)
V_CSS = re.search(r'styles\.css\?v=([0-9a-z]+)', about).group(1)
V_JS = re.search(r'script\.js\?v=([0-9a-z]+)', about).group(1)
V_CONSENT = re.search(r'analytics-consent\.js\?v=([0-9a-z]+)', about).group(1)
V_POPUP = re.search(r'promo-banner\.js\?v=([0-9a-z]+)', about).group(1)
V_PROMO = '20261223a'

CAT = '/assets/promo-cat-ny.webp'  # кот в новогодней шапке

STEPS = [
    'Оставьте заявку до <span data-promo-deadline>15 января</span> включительно.',
    'Мы ответим в течение дня и подберём группу под задачу ученика.',
    'В январе пройдите диагностику и 3 занятия в группе. Каждая встреча длится 60 минут и проходит онлайн.',
    'После последнего урока — короткое видео о ваших впечатлениях.',
]
FAQ = [
    ('Что если мест не хватит?', 'Бесплатный первый урок остаётся за вами — запишем на удобное время.'),
    ('Обязательно ли показывать лицо?', 'Нет. Можно записать только голос и показать тетрадь или экран урока.'),
    ('Что если занятия не понравятся?', 'Так и скажите в видео. Нам нужен честный отзыв.'),
    ('Нужно ли потом покупать абонемент?', 'Нет. Продолжать или нет — решаете вы.'),
]
# Подписи из ТЗ, значения — те, что уже принимает обработчик заявок.
GOALS = [
    ('Школьная математика', 'Школьная программа'),
    ('ОГЭ', 'ОГЭ'),
    ('ЕГЭ', 'ЕГЭ'),
    ('Олимпиадная математика', 'Олимпиада'),
    ('Поступление в школу / класс', 'Поступление в физмат-школу'),
]


def teaser():
    """Короткая карточка акции для главной: всё подробное — на /novyj-god/."""
    return f'''<section class="section promo-ny promo-ny--teaser" id="new-year" aria-labelledby="ny-title"><div class="container"><div class="promo-card">
  <div class="promo-open">
    <div class="promo-head promo-teaser">
      <img class="promo-cat" src="{CAT}" alt="Кот Котоматики в новогодней шапке машет лапой" width="160" height="191" loading="lazy">
      <div class="promo-head-text">
        <h2 id="ny-title">Новогодний подарок от Котоматики</h2>
        <p class="promo-offer"><b>Диагностика и 3 занятия в группе бесплатно.</b> Взамен мы просим лишь видеоотзыв. Заявки до <span data-promo-deadline>15 января</span> включительно.</p>
      </div>
      <div class="promo-teaser-side">
        <p class="promo-counter" aria-live="polite">Осталось <b data-promo-left>14</b> из <span data-promo-total>20</span> <span data-promo-places-word>мест</span></p>
        <a class="btn primary" href="/novyj-god/" data-metrika-goal="promo_home_more_click">Подробнее</a>
      </div>
    </div>
  </div>
  <div class="promo-closed" hidden>
    <img class="promo-cat" src="{CAT}" alt="Кот Котоматики в новогодней шапке" width="160" height="191" loading="lazy">
    <div>
      <h2>Приём заявок на новогоднюю акцию завершён</h2>
      <p>Бесплатный первый урок по-прежнему доступен — запишитесь, и мы подберём преподавателя под задачу.</p>
      <a class="btn primary" href="#lead-form" data-metrika-goal="promo_closed_cta_click">Записаться на бесплатный урок</a>
    </div>
  </div>
</div></div></section>'''


def block(on_page):
    """Один и тот же блок для главной (h2) и для страницы акции (h1)."""
    h = 'h1' if on_page else 'h2'
    lead_href = '/#lead-form' if on_page else '#lead-form'
    steps = ''.join(f'<li><span>{t}</span></li>' for t in STEPS)
    faq = ''.join(
        f'<div class="faq-item"><button class="faq-q" type="button">{q}<span>+</span></button><div class="faq-a">{a}</div></div>'
        for q, a in FAQ)
    classes = ''.join(f'<option>{n}</option>' for n in range(1, 12))
    goals = ''.join(f'<option value="{v}">{t}</option>' for v, t in GOALS)
    return f'''<section class="section promo-ny" id="new-year" aria-labelledby="ny-title"><div class="container"><div class="promo-card">
  <div class="promo-open">
    <div class="promo-head">
      <img class="promo-cat" src="{CAT}" alt="Кот Котоматики в новогодней шапке машет лапой" width="160" height="191" loading="lazy">
      <div class="promo-head-text">
        <{h} id="ny-title">Новогодний подарок от Котоматики</{h}>
        <p class="promo-offer"><b>Диагностика и 3 занятия в группе бесплатно.</b> Взамен мы просим лишь видеоотзыв. Заявки до <span data-promo-deadline>15 января</span> включительно.</p>
      </div>
      <p class="promo-counter" aria-live="polite">Осталось <b data-promo-left>14</b> из <span data-promo-total>20</span> <span data-promo-places-word>мест</span></p>
    </div>
    <div class="promo-grid">
      <div class="promo-info">
        <h3>Как это работает</h3>
        <ol class="promo-steps">{steps}</ol>
        <div class="promo-ask">
          <h3>Что мы попросим взамен</h3>
          <p>Видео на 30–60 секунд о впечатлениях от занятий. Можно без лица в кадре — только голос и тетрадь. Нам важен честный отзыв, не обязательно хвалебный. Видео мы можем разместить на сайте и в соцсетях школы — только с вашего письменного согласия.</p>
        </div>
        <p class="promo-fit"><b>Кому подойдёт.</b> Ученикам 1–11 классов с конкретной задачей: ОГЭ, ЕГЭ, пробелы в школьной программе, олимпиада, поступление в физмат-школу.</p>
      </div>
      <div class="promo-form-card">
        <h3>Заявка на участие</h3>
        <form data-booking data-promo-form>
          <div class="home-form-grid">
            <div><label for="ny-name">Ваше имя</label><input id="ny-name" name="name" autocomplete="name" inputmode="text" placeholder="Как к вам обращаться?" required></div>
            <div><label for="ny-student">Имя ученика</label><input id="ny-student" name="student" autocomplete="off" inputmode="text" placeholder="Имя ребёнка" required></div>
            <div><label for="ny-class">Класс ученика</label><select id="ny-class" name="class" required><option value="">Выберите класс</option>{classes}</select></div>
            <div><label for="ny-goal">Задача</label><select id="ny-goal" name="goal" required><option value="">Выберите задачу</option>{goals}</select></div>
            <div class="full"><label for="ny-contact">Телефон</label><input id="ny-contact" name="contact" type="tel" autocomplete="tel" autocapitalize="off" spellcheck="false" placeholder="+7 999 123-45-67" required></div>
            <div class="full"><label for="ny-comment">Что сейчас трудно? <span class="promo-optional">необязательно</span></label><textarea id="ny-comment" name="comment" rows="3" placeholder="Например: дроби, текстовые задачи, вторая часть ОГЭ"></textarea></div>
            <div class="full consent-row"><label class="consent-label"><input type="checkbox" name="consent" required><span>Согласен(на) с <a href="/novyj-god/usloviya/">условиями акции</a> и обработкой персональных данных — моих и ученика. Подтверждаю, что я родитель или законный представитель ученика. <a href="/consent/">Текст согласия</a> · <a href="/privacy/">Политика обработки данных</a>.</span></label></div>
            <div class="full"><button class="btn primary home-submit" type="submit">Отправить заявку</button><div class="notice" role="status" aria-live="polite"></div></div>
          </div>
        </form>
      </div>
    </div>
    <div class="promo-faq">
      <h3>Вопросы об акции</h3>
      <div class="faq">{faq}</div>
      <a class="promo-terms-link" href="/novyj-god/usloviya/">Полные условия акции</a>
    </div>
  </div>
  <div class="promo-closed" hidden>
    <img class="promo-cat" src="{CAT}" alt="Кот Котоматики в новогодней шапке" width="160" height="191" loading="lazy">
    <div>
      <{h}>Приём заявок на новогоднюю акцию завершён</{h}>
      <p>Бесплатный первый урок по-прежнему доступен — запишитесь, и мы подберём преподавателя под задачу.</p>
      <a class="btn primary" href="{lead_href}" data-metrika-goal="promo_closed_cta_click">Записаться на бесплатный урок</a>
    </div>
  </div>
  <!-- TODO(акция): в феврале добавить сюда видео участников и включить showReviews в promo-config.js -->
  <div class="promo-reviews" data-promo-reviews hidden>
    <h3>Отзывы участников новогодней акции</h3>
    <div class="promo-reviews-list"></div>
  </div>
</div></div></section>'''


def page(path, title, desc, body, robots='index,follow', with_form=False):
    depth = path.count('/')
    up = '../' * depth
    url = 'https://kotomatika.ru/' + path
    config = f'<script src="{up}config.js?v=20260921-conversion2"></script>\n' if with_form else ''
    html = f'''<!DOCTYPE html>
<html lang="ru"><head>
<script defer src="{up}analytics-consent.js?v={V_CONSENT}"></script>
<script defer src="{up}promo-banner.js?v={V_POPUP}"></script>
<script defer src="{up}promo-config.js"></script>
<script defer src="{up}promo.js?v={V_PROMO}"></script>
<meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/>
<title>{title}</title>
<meta content="{desc}" name="description"/>
<meta content="{robots}" name="robots"/>
<link href="{url}" rel="canonical"/><link href="https://kotomatika.ru/favicon.png" rel="icon" sizes="120x120" type="image/png"/>
<meta content="website" property="og:type"/><meta content="Котоматика" property="og:site_name"/>
<meta content="{title}" property="og:title"/><meta content="{desc}" property="og:description"/>
<meta content="{url}" property="og:url"/><meta content="https://kotomatika.ru/assets/og-image.jpg" property="og:image"/>
<link href="{up}styles.css?v={V_CSS}" rel="stylesheet"/>
</head><body>

{DECOR}
{HEADER}
<main>{body}</main>
{FOOTER}
{config}<script src="{up}script.js?v={V_JS}"></script>
</body></html>
'''
    os.makedirs(path, exist_ok=True)
    open(path + 'index.html', 'w', encoding='utf-8').write(html)


TERMS = '''<!-- TODO(акция): текст условий проверить юристом. -->
<section class="hero-small"><div class="container"><h1>Условия новогодней акции «Диагностика и 3 занятия в группе за видеоотзыв»</h1></div></section>
<section class="section"><div class="container promo-terms">
<h2>Организатор</h2>
<p>ИП Пазуратий Иван Сергеевич, ИНН 502753263447, ОГРНИП 325508100475372 (онлайн-школа математики «Котоматика»).</p>
<h2>Сроки</h2>
<p>Заявки принимаются до 15 января 2027 года включительно по московскому времени. Занятия проходят в январе 2027 года.</p>
<h2>Количество мест</h2>
<p>20 мест. Участники выбираются по заявкам с учётом задачи ученика и свободного времени преподавателей.</p>
<h2>Что получает участник</h2>
<p>Бесплатная диагностика и 3 занятия в группе. Все четыре встречи проходят онлайн и длятся по 60 минут.</p>
<h2>Что мы просим</h2>
<p>После последнего занятия записать видео на 30–60 секунд о впечатлениях. Принимается любой честный отзыв. Лицо в кадре не обязательно.</p>
<h2>Публикация видео</h2>
<p>Школа может разместить видео на сайте и в своих соцсетях только с письменного согласия родителя (законного представителя). Решение о публикации принимает школа.</p>
<h2>Покупка занятий</h2>
<p>Участие в акции не обязывает покупать занятия.</p>
<h2>Если место не досталось</h2>
<p>Участнику доступен бесплатный первый урок на общих условиях.</p>
<h2>Персональные данные</h2>
<p>Обработка персональных данных — по <a href="/privacy/">политике конфиденциальности</a> и <a href="/consent/">согласию на обработку данных</a>.</p>
<p class="promo-terms-back"><a class="btn primary" href="/novyj-god/">Вернуться к акции</a></p>
</div></section>'''


def main():
    # 1) Главная: блок между маркерами (при первом запуске — сразу после первого экрана).
    p = 'index.html'
    s = open(p, encoding='utf-8').read()
    start, end = '<!-- promo:new-year:start -->', '<!-- promo:new-year:end -->'
    chunk = f'{start}\n{teaser()}\n{end}'
    if start in s:
        s = re.sub(re.escape(start) + '.*?' + re.escape(end), lambda _: chunk, s, flags=re.S)
    else:
        anchor = '<section class="home-quiz-strip">'
        assert anchor in s
        s = s.replace(anchor, chunk + '\n\n' + anchor, 1)
    open(p, 'w', encoding='utf-8').write(s)

    # 2) Страница акции.
    page('novyj-god/', 'Диагностика и 3 занятия в группе бесплатно — Котоматика',
         'Бесплатная диагностика и 3 занятия в группе по математике онлайн за короткий видеоотзыв. 20 мест. Заявки до 15 января 2027 года включительно.',
         block(True), with_form=True)

    # 3) Условия.
    page('novyj-god/usloviya/', 'Условия новогодней акции — Котоматика',
         'Полные условия новогодней акции онлайн-школы математики «Котоматика»: сроки, количество мест, что получает участник.',
         TERMS)


if __name__ == '__main__':
    main()
    print('ok')
