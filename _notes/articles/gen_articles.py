import re, json, os
src=open('about/index.html',encoding='utf-8').read()
decor=re.search(r'<div aria-hidden="true" class="math-decor-layer">.*?</div>',src,re.S).group(0)
header=re.search(r'<header class="header">.*?</header>',src,re.S).group(0)
footer=re.search(r'<footer class="footer">.*?</footer>',src,re.S).group(0)
V_CSS=re.search(r'styles\.css\?v=([0-9a-z]+)',src).group(1)
V_JS=re.search(r'script\.js\?v=([0-9a-z]+)',src).group(1)
ORG='{"@context":"https://schema.org","@type":"EducationalOrganization","name":"Котоматика","url":"https://kotomatika.ru","logo":"https://kotomatika.ru/assets/kotomatika-cat.webp","description":"Онлайн-школа математики: индивидуальные занятия, подготовка к ОГЭ и ЕГЭ."}'
def crumbs(items):
    return json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]},ensure_ascii=False)
def page(path,title,desc,ogtype,ld,body,depth):
    up='../'*depth
    url='https://kotomatika.ru/'+path
    h=f'''<!DOCTYPE html>

<html lang="ru"><head>
<script defer src="{up}analytics-consent.js?v=20261207"></script>
<script defer src="{up}promo-banner.js?v=20261209"></script>
<script defer src="{up}promo-config.js"></script>
<script defer src="{up}promo.js?v=20261209c"></script>
<meta charset="utf-8"/><meta content="width=device-width,initial-scale=1" name="viewport"/>
<title>{title}</title>
<meta content="{desc}" name="description"/>
<meta content="index,follow" name="robots"/>
<link href="{url}" rel="canonical"/><link href="https://kotomatika.ru/favicon.png" rel="icon" sizes="120x120" type="image/png"/>
<meta content="{ogtype}" property="og:type"/><meta content="Котоматика" property="og:site_name"/>
<meta content="{title}" property="og:title"/><meta content="{desc}" property="og:description"/>
<meta content="{url}" property="og:url"/><meta content="https://kotomatika.ru/assets/og-image.jpg" property="og:image"/>
<meta content="summary_large_image" name="twitter:card"/><meta content="{title}" name="twitter:title"/><meta content="{desc}" name="twitter:description"/><meta content="https://kotomatika.ru/assets/og-image.jpg" name="twitter:image"/>
<link href="{up}styles.css?v={V_CSS}" rel="stylesheet"/>
{''.join(f'<script type="application/ld+json">{x}</script>' for x in ld)}</head><body>

{decor}
{header}
<main>{body}</main>
{footer}
<script src="{up}script.js?v={V_JS}"></script>
</body></html>
'''
    os.makedirs(path,exist_ok=True)
    open(path+'index.html','w',encoding='utf-8').write(h)


MON={'11':'ноября','12':'декабря','01':'января','02':'февраля','03':'марта','04':'апреля','05':'мая','06':'июня','07':'июля','08':'августа','09':'сентября','10':'октября'}
def human(d):
    y,m,dd=d.split('-');return f"{int(dd)} {MON[m]} {y}"
ARTS=[
 dict(slug='olimpiadnaya-matematika',title='Олимпиадная математика: зачем она ребёнку и чем отличается от школьной',
      desc='Что такое олимпиадная математика, чем она отличается от школьной, что даёт ребёнку и с какого класса начинать. Пример олимпиадной задачи с решением.',
      tag='Олимпиады',date='2026-11-28',mins=5,file='article4.html',
      teaser='Чем олимпиадная задача отличается от школьной, что она даёт ребёнку, кому подходит и с какого класса начинать. С примером задачи и решением.',
      cta=('Хотите попробовать олимпиадные задачи?','На бесплатном пробном уроке решим несколько нестандартных задач и поймём, интересно ли это ребёнку.')),
 dict(slug='s-kakogo-vozrasta-zanimatsya-matematikoy',title='В каком возрасте лучше начать заниматься математикой',
      desc='С какого возраста заниматься математикой с ребёнком: что уместно до школы, в 1–4, 5–7, 8–9 и 10–11 классе и когда начинать готовиться к ОГЭ и ЕГЭ.',
      tag='Возраст и старт',date='2026-11-28',mins=4,file='article3.html',
      teaser='Что уместно до школы и в каждом классе, когда начинать готовиться к ОГЭ и ЕГЭ и почему поздно не бывает.',
      cta=('Хотите понять, с чего начать?','На бесплатном пробном уроке оценим уровень ребёнка и подскажем, что делать именно в его возрасте.')),
 dict(slug='vpr-po-matematike',title='ВПР по математике в 2027 году: что это, влияет ли на оценки и нужно ли готовиться',
      desc='ВПР по математике в 2027 году: сроки, классы, влияет ли работа на оценки и как спокойно подготовиться. Объясняем родителям без паники.',
      tag='ВПР',date='2026-11-28',mins=4,file='article2.html',
      teaser='Сроки ВПР весной 2027 года, кто пишет, пойдёт ли оценка в журнал и как подготовиться без натаскивания и паники.',
      cta=('Подготовим к ВПР спокойно','Индивидуально или в небольшой группе. На бесплатном пробном уроке посмотрим, какие темы проседают, и подскажем, как их подтянуть.')),
 dict(slug='rebenok-ne-ponimaet-matematiku',title='Ребёнок не понимает математику: почему так бывает и что делать родителям',
      desc='Почему у ребёнка появляются пробелы по математике, как самому найти, где он потерял нить, и что делать дальше. Советы и случай из практики онлайн-школы Котоматика.',
      tag='Пробелы в знаниях',date='2026-11-28',mins=6,file='article1.html',
      teaser='Почему у ребёнка появляются пробелы, как самому найти, где он потерял нить, и что делать дальше. Шесть простых проверок для родителей и случай из нашей практики.',
      cta=('Не знаете, с чего начать?','На первом уроке найдём, где у ребёнка пробел, и расскажем, как его закрыть.')),
]
SP='_notes/articles/'
for a in ARTS:
    SLUG='articles/'+a['slug']+'/'
    body=open(SP+a['file'],encoding='utf-8').read()
    ld=json.dumps({"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['desc'],"datePublished":a['date'],"dateModified":a['date'],"inLanguage":"ru","mainEntityOfPage":"https://kotomatika.ru/"+SLUG,"image":"https://kotomatika.ru/assets/og-image.jpg","author":{"@type":"Organization","name":"Котоматика","url":"https://kotomatika.ru/"},"publisher":{"@type":"Organization","name":"Котоматика","logo":{"@type":"ImageObject","url":"https://kotomatika.ru/assets/kotomatika-cat.webp"}}},ensure_ascii=False)
    art=f"""<section class="hero-small article-hero"><div class="container article-narrow"><div class="breadcrumb"><a href="/">Главная</a> / <a href="/articles/">Статьи</a></div><div class="eyebrow">Статья для родителей</div><h1>{a['title']}</h1><div class="article-meta"><time datetime="{a['date']}">{human(a['date'])}</time> · {a['mins']} минут{'ы' if a['mins'] in (2,3,4) else ''} чтения</div></div></section>
<section class="section article-section"><div class="container article-narrow"><article class="article-body">
{body}
</article>
<aside class="article-cta"><div><div class="eyebrow">Бесплатный пробный урок</div><h2>{a['cta'][0]}</h2><p>{a['cta'][1]}</p></div><a class="btn primary" href="/booking/" data-metrika-goal="article_cta">Записаться на бесплатный урок</a></aside>
<p class="article-back"><a href="/articles/">← Все статьи</a></p>
</div></section>"""
    page(SLUG,a['title']+' | Котоматика',a['desc'],'article',[ORG,ld,crumbs([("Главная","https://kotomatika.ru/"),("Статьи","https://kotomatika.ru/articles/"),(a['title'],"https://kotomatika.ru/"+SLUG)])],art,2)
cards=''.join(f"""<a class="article-card" href="/articles/{a['slug']}/"><div class="article-card-tag">{a['tag']}</div><h2>{a['title']}</h2><p>{a['teaser']}</p><div class="article-card-meta"><time datetime="{a['date']}">{human(a['date'])}</time> · {a['mins']} минут{'ы' if a['mins'] in (2,3,4) else ''} чтения</div><span class="article-card-more">Читать статью →</span></a>
""" for a in ARTS)
LT='Статьи о математике для родителей — Котоматика'
LD='Статьи преподавателей Котоматики для родителей: почему у ребёнка не получается математика, как найти пробелы, как готовиться к ВПР, ОГЭ и ЕГЭ.'
lst=f"""<section class="hero-small"><div class="container"><div class="breadcrumb"><a href="/">Главная</a> / Статьи</div><div class="eyebrow">Наши статьи</div><h1>Статьи для родителей</h1><p class="lead about-lead">Пишем о том, как помочь ребёнку понять математику: разбираем трудные темы, задания ОГЭ и ЕГЭ, отвечаем на частые вопросы родителей. Без сложных терминов, на примерах из наших уроков.</p></div></section>
<section class="section article-list-section"><div class="container"><div class="article-list">
{cards}</div></div></section>"""
page('articles/',LT,LD,'website',[ORG,crumbs([("Главная","https://kotomatika.ru/"),("Статьи","https://kotomatika.ru/articles/")])],lst,1)
