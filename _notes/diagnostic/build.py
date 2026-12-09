import re, json
src=open('about/index.html',encoding='utf-8').read()
decor=re.search(r'<div aria-hidden="true" class="math-decor-layer">.*?</div>',src,re.S).group(0)
header=re.search(r'<header class="header">.*?</header>',src,re.S).group(0)
footer=re.search(r'<footer class="footer">.*?</footer>',src,re.S).group(0)
css=re.search(r'styles\.css\?v=[0-9a-z]+',src).group(0)
js=re.search(r'script\.js\?v=[0-9a-z]+',src).group(0)
Q=[("Оценки по математике стали ниже, чем раньше?",["Да, заметно ниже","Немного, оценки «плавают»","Нет, держатся или растут"]),
("Ребёнок говорит «я не понимаю» или «я гуманитарий»?",["Да, говорит регулярно","Иногда, когда становится трудно","Нет, так не говорит"]),
("Домашка по математике занимает заметно больше времени, чем другие предметы?",["Да, это самый долгий предмет","Бывает, если тема сложная","Нет, как и остальные"]),
("Ребёнок знает правило, но всё равно ошибается в похожих задачах?",["Да, постоянно","Бывает, когда задача новая","Нет, применяет уверенно"]),
("Может ли ребёнок объяснить, почему решил именно так?",["Нет, чаще всего не может","Не всегда, объясняет с подсказками","Да, объясняет легко"]),
("Ему трудно понять, что спрашивают в текстовой задаче?",["Да, обычно нужна помощь","Иногда, в длинных задачах","Нет, разбирается сам"]),
("Как ребёнок считает: быстро ли и без пальцев?",["Медленно, нужны пальцы или калькулятор","Нормально, но в сложных примерах сбивается","Уверенно считает в уме"]),
("Путается ли он в темах прошлых лет: таблица умножения, дроби, отрицательные числа?",["Да, ошибки даже в базовых темах","Иногда, но быстро вспоминает","Нет, база твёрдая"]),
("Как ребёнок относится к математике?",["Раздражается, расстраивается или избегает","Спокойно, но без интереса","Нормально, а то и с интересом"]),
("Был ли недавно перерыв в занятиях: болезнь, смена учителя, переход в другую школу?",["Да, недавно","Был, но давно","Нет"])]
qs=''.join(f'''<fieldset class="quiz-q" data-q="{i}"><legend><span class="quiz-num">{i+1}</span>{q}</legend><div class="quiz-opts">
<label><input type="radio" name="q{i}" value="2"><span>{o[0]}</span></label><label><input type="radio" name="q{i}" value="1"><span>{o[1]}</span></label><label><input type="radio" name="q{i}" value="0"><span>{o[2]}</span></label></div></fieldset>''' for i,(q,o) in enumerate(Q))
TITLE='Тест для родителей: есть ли у ребёнка пробелы по математике | Котоматика'
DESC='Бесплатный тест для родителей из 10 вопросов: за 2 минуты узнайте, есть ли у ребёнка пробелы по математике, и что делать дальше.'
url='https://kotomatika.ru/diagnostic/'
ld=[{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Главная","item":"https://kotomatika.ru/"},{"@type":"ListItem","position":2,"name":"Тест на пробелы","item":url}]}]
html=f'''<!DOCTYPE html>

<html lang="ru"><head>
<script defer src="../analytics-consent.js?v=20261207"></script>
<script defer src="../promo-banner.js?v=20261209"></script>
<script defer src="../promo-config.js"></script>
<script defer src="../promo.js?v=20261209c"></script>
<meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/>
<title>{TITLE}</title>
<meta content="{DESC}" name="description"/>
<meta content="index,follow" name="robots"/>
<link href="{url}" rel="canonical"/><link href="https://kotomatika.ru/favicon.png" rel="icon" sizes="120x120" type="image/png"/>
<meta content="website" property="og:type"/><meta content="Котоматика" property="og:site_name"/>
<meta content="{TITLE}" property="og:title"/><meta content="{DESC}" property="og:description"/>
<meta content="{url}" property="og:url"/><meta content="https://kotomatika.ru/assets/og-image.jpg" property="og:image"/>
<meta content="summary_large_image" name="twitter:card"/>
<link href="../{css}" rel="stylesheet"/>
<script type="application/ld+json">{json.dumps(ld[0],ensure_ascii=False)}</script></head><body>

{decor}
{header}
<main>
<section class="hero-small article-hero"><div class="container article-narrow"><div class="breadcrumb"><a href="/">Главная</a> / Тест на пробелы</div><div class="eyebrow">Тест для родителей · 2 минуты</div><h1>Есть ли у ребёнка пробелы по математике?</h1><p class="lead about-lead">Ответьте на 10 вопросов о том, как ребёнок занимается математикой. В конце покажем, насколько вероятны пробелы и что с этим делать. Тест анонимный, ничего оставлять не нужно.</p></div></section>
<section class="section article-section"><div class="container article-narrow">
<form class="quiz" id="gapQuiz" novalidate>
{qs}
<p class="quiz-error" id="quizError" hidden>Ответьте, пожалуйста, на все вопросы — осталось: <b id="quizLeft"></b>.</p>
<button class="btn primary quiz-submit" type="submit" data-metrika-goal="quiz_submit">Показать результат</button>
</form>
<div class="quiz-result" id="quizResult" hidden tabindex="-1">
<div class="eyebrow" id="qrEyebrow"></div><h2 id="qrTitle"></h2><p id="qrText"></p><ul class="article-tips" id="qrTips"></ul>
<aside class="article-cta"><div><div class="eyebrow">Бесплатный пробный урок</div><h2>Проверим точно</h2><p>Тест показывает только признаки. На бесплатном уроке преподаватель проверит темы прошлых лет и скажет, где именно пробел.</p></div><a class="btn primary" href="/booking/?goal=gaps" data-metrika-goal="quiz_cta_booking">Записаться на бесплатный урок</a></aside>
<p class="article-back"><a href="/articles/rebenok-ne-ponimaet-matematiku/">Как самому найти пробел — читать статью →</a> &nbsp; <button class="quiz-reset" type="button" id="quizReset">Пройти ещё раз</button></p>
</div>
</div></section>
</main>
{footer}
<script src="../{js}"></script>
<script src="quiz.js?v=20261202"></script>
</body></html>
'''
open('diagnostic/index.html','w',encoding='utf-8').write(html)
