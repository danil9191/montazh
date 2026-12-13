"""Отдельные страницы портфолио под каждое направление (Данил 13.12.2026: «отдельно под казино, отдельно под motion дизайн,
отдельно под монтаж… и потом сделать отдельный под игры»). Источник — главная index.html (общая, всё вместе) и casino/index.html.
Правишь главную — запусти снова:  python tools/make_pages.py   (из папки portfolio-site)
  edit/    — только монтаж рилсов и шортсов (русский)
  motion/  — только моушн и 3D (русский)
  en/      — старый адрес английской страницы: переадресация на casino/ (ссылка уже в резюме и у Никиты)
Отклики сторожа дают ссылку своего направления: монтаж → /montazh/edit, моушн и 3D → /montazh/motion, слоты → /montazh/casino.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = (ROOT / "index.html").read_text(encoding="utf-8")


def cut(html, start, end):
    i = html.index(start)
    j = html.index(end, i) + len(end)
    return html[:i] + html[j:]


def sub(html, old, new):
    assert html.count(old) == 1, old[:60]
    return html.replace(old, new)


def deeper(html):
    """Страница лежит на уровень ниже: пути к общим файлам через ../"""
    html = re.sub(r'(src|href|content|poster)="(media/|favicon|apple-touch)', r'\1="../\2', html)
    html = html.replace("`media/${id}", "`../media/${id}").replace('poster="media/${id}', 'poster="../media/${id}')
    return html


MOTION_START, MOTION_END = '<section id="motion">', "</section>\n"
WORK_START, WORK_END = '<section id="work">', "</section>\n"
NAV_OLD = '<nav><a href="edit/">Монтаж</a><a href="motion/">Моушн и 3D</a><a href="casino/">Слоты · EN</a><a href="#contact">Связаться</a></nav>'

# ---- монтаж ----
e = cut(SRC, MOTION_START, MOTION_END)
e = sub(e, "<title>Данил Кощеев — монтаж рилсов и шортсов, моушн-дизайн и 3D</title>",
        "<title>Данил Кощеев — монтаж рилсов и шортсов</title>")
e = sub(e, NAV_OLD, '<nav><a href="#work">Работы</a><a href="../motion/">Моушн и 3D</a><a href="#contact">Связаться</a></nav>')
e = sub(e, '<p class="lbl">Монтаж и моушн-дизайн</p>', '<p class="lbl">Монтаж рилсов и шортсов</p>')
e = sub(e, "Нарезки из подкастов, разговорные рилсы, моушн-графика и 3D.", "Нарезки из подкастов, разговорные рилсы и ролики-советы.")
e = sub(e, '<a href="casino/">Креативы для игровых студий — английская страница →</a>', '<a href="../motion/">Моушн-дизайн и 3D →</a>')
e = e.replace('<link rel="alternate" hreflang="en" href="casino/">\n', "")
e = sub(e, '<a class="name" href="#">Данил Кощеев <i>·</i> монтаж и моушн</a>', '<a class="name" href="../">Данил Кощеев <i>·</i> монтаж</a>')
(ROOT / "edit").mkdir(exist_ok=True)
(ROOT / "edit" / "index.html").write_text(deeper(e), encoding="utf-8", newline="\n")

# ---- моушн и 3D ----
m = cut(SRC, WORK_START, WORK_END)
m = sub(m, "<title>Данил Кощеев — монтаж рилсов и шортсов, моушн-дизайн и 3D</title>",
        "<title>Данил Кощеев — моушн-дизайн и 3D</title>")
m = re.sub(r'<meta name="description" content="[^"]*">',
           '<meta name="description" content="Моушн-дизайнер: анимация в After Effects, 3D в Blender, персонажи, предметы, сцены и совмещение с видео.">', m)
m = sub(m, '<meta property="og:title" content="Данил Кощеев — монтаж и моушн-дизайн">',
        '<meta property="og:title" content="Данил Кощеев — моушн-дизайн и 3D">')
m = sub(m, '<meta property="og:description" content="Рилсы и шортсы от исходника до готового ролика.">',
        '<meta property="og:description" content="Персонажи, предметы и сцены для рекламы и роликов-историй.">')
m = sub(m, 'content="media/pod-seo.jpg"', 'content="media/room.jpg"')
m = m.replace('<link rel="alternate" hreflang="en" href="casino/">\n', "")
m = sub(m, '<a class="name" href="#">Данил Кощеев <i>·</i> монтаж и моушн</a>', '<a class="name" href="../">Данил Кощеев <i>·</i> моушн и 3D</a>')
m = sub(m, NAV_OLD, '<nav><a href="#motion">Работы</a><a href="../edit/">Монтаж</a><a href="#contact">Связаться</a></nav>')
m = sub(m, '<p class="lbl">Монтаж и моушн-дизайн</p>', '<p class="lbl">Моушн-дизайн и 3D</p>')
m = sub(m, '<h1 style="margin-top:18px">Рилсы и шортсы <em>от исходника</em> до готового ролика.</h1>',
        '<h1 style="margin-top:18px">Персонажи, предметы <em>и сцены</em> для рекламы.</h1>')
m = re.sub(r'<p class="lead">.*?</p>',
           '<p class="lead">Анимация в After Effects и 3D в Blender: персонаж из рисунка, предмет крупным планом, пролёт камеры '
           'через весь дом, совмещение с живым видео. Работаю удалённо из Кореи, пробную сцену делаю по вашему заданию.</p>', m, count=1)
m = sub(m, '<a class="btn" href="#work">Смотреть работы</a>', '<a class="btn" href="#motion">Смотреть работы</a>')
m = sub(m, '<div><b>100+</b><span>коротких роликов</span></div>', '<div><b>Blender</b><span>и After Effects</span></div>')
m = sub(m, '<span>монтажа и моушн-дизайна</span>', '<span>моушн-дизайна и монтажа</span>')
m = re.sub(r'<figure class="screen player" style="margin:0" data-id="pod-seo" data-hero data-label="[^"]*"></figure>',
           '<figure class="screen player" style="margin:0" data-id="room" data-hero data-label="Смотреть «Потерянное кольцо» со звуком"></figure>', m)
m = sub(m, '<div><b>Разбираю задачу</b><p>Смотрю исходник и ваш образец: темп, текст, звук.</p></div>',
        '<div><b>Разбираю задачу</b><p>Смотрю ваш образец и бренд: стиль, цвета, настроение.</p></div>')
m = sub(m, '<div><b>Нахожу зацепку</b><p>Выбираю сильный момент и собираю первые секунды так, чтобы не пролистали.</p></div>',
        '<div><b>Раскадровка</b><p>Показываю кадры до анимации, чтобы правки были на бумаге, а не в готовом ролике.</p></div>')
m = sub(m, '<div><b>Монтаж и графика</b><p>Субтитры, текст по смыслу, звук на каждое действие.</p></div>',
        '<div><b>Анимация и 3D</b><p>Модель, свет, камера, движение. Звук под каждое действие.</p></div>')
m = sub(m, '<h2 style="margin-top:18px">Нужен монтаж?<br><em>Напишите.</em></h2>',
        '<h2 style="margin-top:18px">Нужна анимация?<br><em>Напишите.</em></h2>')
m = sub(m, '<span>Пробный ролик на вашем материале</span>', '<span>Пробная сцена по вашему заданию</span>')
m = sub(m, '<a href="casino/">Креативы для игровых студий — английская страница →</a>',
        '<a href="../casino/">Рекламные креативы для игр — английская страница →</a>')
(ROOT / "motion").mkdir(exist_ok=True)
(ROOT / "motion" / "index.html").write_text(deeper(m), encoding="utf-8", newline="\n")

# ---- старый en/ → casino/ ----
(ROOT / "en" / "index.html").write_text("""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Danil Koshcheev — motion designer</title>
<link rel="canonical" href="https://danil9191.github.io/montazh/casino/">
<meta http-equiv="refresh" content="0; url=../casino/">
<script>location.replace("../casino/" + location.hash)</script>
</head><body><a href="../casino/">danil9191.github.io/montazh/casino</a></body></html>
""", encoding="utf-8", newline="\n")
print("ok: edit, motion, en -> casino")
