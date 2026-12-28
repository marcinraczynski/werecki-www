import content as C, html
e=html.escape
def img(n,alt,sizes="(min-width:900px) 46vw, 92vw",cls="",lazy=True,w=1400,h=934):
    return f'<img {"class=%s "%cls if cls else ""}{"loading=lazy " if lazy else ""}src="img/{n}-800.webp" srcset="img/{n}-800.webp 800w, img/{n}-1400.webp 1400w" sizes="{sizes}" alt="{e(alt)}" width="{w}" height="{h}">'
NAV=[("index.html","Start"),("o-mnie.html","O mnie"),("aktualnosci.html","Aktualności"),("index.html#spotkanie","Kontakt")]
def page(fn,title,desc,body,cur,solid=False):
    nav="".join(f'<a href="{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in NAV)
    mnav="".join(f'<li style="--i:{i}"><a href="{h}"{" aria-current=page" if h==cur else ""}><i>0{i+1}</i>{t}</a></li>' for i,(h,t) in enumerate(NAV))
    duties="".join(f"<li><b>{d}</b> {t}<br>{p}</li>" for d,t,p in C.DUTIES)
    out=f'''<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{e(desc)}">
<meta name="claude:search" content="Podgląd nowej strony Krystiana Wereckiego w śliwkowej kolorystyce: strona główna, O mnie z osią czasu, aktualności i wpis.">
<meta name="theme-color" content="#3A0E26">
<meta name="robots" content="noindex, nofollow">
<link rel="stylesheet" href="fonts.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#tresc">Przejdź do treści</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html">Krystian Werecki</a>
    <nav class="nav" id="nav" aria-label="Główne">{nav}</nav>
    <a class="btn btn--main top__cta" href="index.html#spotkanie">Umów spotkanie</a>
    <button class="burger" type="button" aria-controls="mnav" aria-expanded="false" aria-label="Otwórz menu"><span></span><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav" inert>
  <div class="mnav__in">
    <ul class="mnav__list">{mnav}</ul>
    <div class="mnav__foot" style="--i:4">
      <a class="btn btn--main" href="index.html#spotkanie">Umów spotkanie</a>
      <p class="mnav__soc"><a href="{C.FB}">Facebook</a><a href="{C.IG}">Instagram</a><a href="{C.LI}">LinkedIn</a></p>
    </div>
  </div>
</div>
<main id="tresc">
{body}
</main>
<footer class="foot">
  <div class="wrap">
    <p class="foot__big">Świdnica <em>przede wszystkim</em></p>
    <div class="foot__grid">
      <div><b class="foot__name">Krystian Werecki</b><p>Zastępca prezydenta Świdnicy. Odpowiada za mieszkania, szkoły, sport, komunikację miejską i odpady.</p>
        <p class="soc"><a href="{C.FB}">Facebook</a><a href="{C.IG}">Instagram</a><a href="{C.LI}">LinkedIn</a></p></div>
      <div><h2>Strona</h2><ul><li><a href="index.html">Start</a></li><li><a href="o-mnie.html">O mnie</a></li><li><a href="aktualnosci.html">Aktualności</a></li><li><a href="index.html#spotkanie">Spotkajmy się</a></li></ul></div>
      <div><h2>Dyżury</h2><ul>{duties}</ul></div>
      <div><h2>Kontakt</h2><ul><li>Urząd Miejski w Świdnicy</li><li><a href="{C.TEL}">{C.PHONE}</a></li><li><a href="mailto:{C.MAIL}">{C.MAIL}</a></li></ul></div>
    </div>
    <div class="foot__end"><span>© 2026 Krystian Werecki</span><a href="polityka-prywatnosci.html">Polityka prywatności</a><a href="#tresc">Do góry</a></div>
  </div>
</footer>
<dialog class="lb" aria-label="Galeria zdjęć">
  <figure class="lb__fig"><img class="lb__img" alt=""><figcaption class="lb__cap"></figcaption></figure>
  <button class="lb__btn lb__prev" type="button" aria-label="Poprzednie zdjęcie"></button>
  <button class="lb__btn lb__next" type="button" aria-label="Następne zdjęcie"></button>
  <button class="lb__close" type="button" aria-label="Zamknij galerię"></button>
  <p class="lb__count" aria-live="polite"></p>
</dialog>
<script src="site.js"></script>
</body>
</html>
'''
    open(fn,"w",encoding="utf-8").write(out)

def subhero(tag,h1,lead,pic="",bg=""):
    bgi=f'<img class="hero__city" src="img/{bg}-1400.webp" srcset="img/{bg}-800.webp 800w, img/{bg}-1400.webp 1400w" sizes="100vw" alt="" width="1400" height="934">' if bg else ""
    return f'''<section class="hero hero--sub">{bgi}
  <div class="wrap"><div class="hero__txt"><p class="eye">{tag}</p><h1>{h1}</h1><p class="hero__lead">{lead}</p></div>{pic}</div>
</section>'''

def strips(items,cls=""):
    return f'<div class="strips {cls} rv">'+"".join(f'<div style="--pos:{pos}">{img(n,alt,"(min-width:900px) 16vw, 30vw",w=w,h=h)}</div>' for n,alt,pos,w,h in items)+'</div>'
MEET={"start":[("rozmowa_seniorki","Krystian Werecki rozmawia z seniorkami","88% 30%"),("stoisko_fundacja","Krystian Werecki rozmawia z wolontariuszkami przy stoisku fundacji","70% 35%"),("harcerze","Krystian Werecki z harcerzami w Rynku","50% 30%")],
"omnie":[("rozmowa_seniorki","Krystian Werecki rozmawia z seniorkami","88% 30%"),("potancowka_seniorzy","Krystian Werecki wśród mieszkańców pod ratuszem","42% 30%"),("harcerze","Krystian Werecki z harcerzami w Rynku","50% 30%")]}
def meet(k="start"):
    d="".join(f'<div class="dcard"><b>{a}</b><span>{b}</span><span>{c}</span></div>' for a,b,c in C.DUTIES)
    ph="".join(f'<div class="{"is-open" if i==0 else ""}" style="--pos:{pos}">{img(n,alt,"(min-width:900px) 60vw, 86vw")}</div>' for i,(n,alt,pos) in enumerate(MEET[k]))
    return f'''<section class="sec meet" id="spotkanie">
  <div class="wrap">
    <div class="rv">
      <p class="eye">Dyżury dla mieszkańców</p>
      <h2>Spotkajmy się <em>i porozmawiajmy</em></h2>
      <p class="meet__p">{C.DUTY_P}</p>
    </div>
    <div class="rv meet__side">
      <div class="duty">{d}</div>
      <div class="meet__cta"><a class="btn btn--main" href="mailto:{C.MAIL}">Napisz wiadomość</a><p>Termin umówisz też pod numerem <a href="{C.TEL}">{C.PHONE}</a></p></div>
    </div>
    <div class="strips__box meet__pics"><div class="strips strips--open rv">{ph}</div><span class="badge"><b>400+</b>rozmów z mieszkańcami</span></div>
  </div>
</section>'''

N=C.NEWS
def ncard(n,cls="ncard",lead=True,sizes="(min-width:1000px) 30vw, 92vw"):
    return f'''<a class="{cls} rv" href="wpis.html"><span class="ncard__img">{img(n["img"],n["alt"],sizes)}<span class="chip">{n["cat"]}</span></span><span class="ncard__txt"><time datetime="{n["iso"]}">{n["date"]}</time><b>{n["title"]}</b>{"<span>%s</span>"%n["lead"] if lead else ""}<i>Czytaj wpis</i></span></a>'''

# ---------- START
areas="".join(f'<li><i>{i:02d}</i><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(C.AREAS,1))
home=f'''<section class="hero" id="top">
  <img class="hero__city" src="img/miasto_rynek-1400.webp" srcset="img/miasto_rynek-800.webp 800w, img/miasto_rynek-1400.webp 1400w" sizes="100vw" alt="" width="1400" height="1296">
  <div class="wrap">
    <div class="hero__txt">
      <p class="eye">{C.ROLE}</p>
      <h1>Świdnica <em>przede wszystkim</em></h1>
      <p class="hero__lead">{C.HERO_LEAD}</p>
      <div class="hero__cta"><a class="btn btn--main" href="o-mnie.html">Poznaj mnie</a><a class="btn btn--ghost" href="#spotkanie">Umów spotkanie</a></div>
    </div>
    <div class="hero__fig"><img src="img/portret-800.webp" srcset="img/portret-800.webp 800w, img/portret-1400.webp 1400w" sizes="(min-width:900px) 46vw, 90vw" alt="Krystian Werecki, uśmiechnięty, w granatowej marynarce" width="1398" height="1589" fetchpriority="high"></div>
    <ul class="hero__soc" aria-label="Media społecznościowe"><li><a href="{C.FB}" aria-label="Facebook"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.6-1.5h1.4V4.4c-.3 0-1.1-.1-2.1-.1-2.2 0-3.6 1.300-3.600 3.700v2.500H8.300v3h2.500V21z"/></svg></a></li><li><a href="{C.IG}" aria-label="Instagram"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="4.500" fill="none" stroke="currentColor" stroke-width="1.800"/><circle cx="12" cy="12" r="3.700" fill="none" stroke="currentColor" stroke-width="1.800"/><circle cx="16.800" cy="7.200" r="1.100"/></svg></a></li><li><a href="{C.LI}" aria-label="LinkedIn"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M6.500 9.500h-3V20h3zM5 4.300a1.800 1.800 0 100 3.600 1.800 1.800 0 000-3.600zM20.500 20v-5.800c0-3-1.600-4.900-4.200-4.900-1.400 0-2.400.700-2.900 1.500V9.500h-3V20h3v-5.600c0-1.400.700-2.300 2-2.300 1.200 0 1.900.900 1.900 2.300V20z"/></svg></a></li></ul>
    <a class="hero__card" href="wpis.html"><small><span>Najnowszy wpis</span><time datetime="{N[0]["iso"]}">{N[0]["date"]}</time></small><b>{N[0]["title"]}</b><span>Czytaj wpis</span></a>
  </div>
</section>

<section class="sec who" id="kim">
  <div class="wrap">
    <div class="strips__box">{strips([("scena_mikrofon","Krystian Werecki w bluzie, z mikrofonem, podczas miejskiego wydarzenia","40% 30%",1400,934),("dzieci_osir","Krystian Werecki z młodymi zawodnikami po biegu","40% 40%",1400,934),("pies_park","Krystian Werecki z psem w parku","22% 20%",1067,1600)],"strips--3")}<span class="badge"><b>2014</b>od tego roku w samorządzie</span></div>
    <div class="who__txt rv">
      <p class="eye">Kim jestem</p>
      <h2>Stąd jestem.<br class="br-d"> <em><span class="nw">Tu się urodziłem,</span> dorastałem</em> <span class="nw">i zaczynałem</span> jako społecznik.</h2>
      <p>{C.INTRO_P[0]}</p>
      <ul class="who__facts">
        <li><b>Prawnik</b><span>absolwent Uniwersytetu Wrocławskiego</span></li>
        <li><b>Społecznik</b><span>od szkoły średniej w Polskim Czerwonym Krzyżu</span></li>
        <li><b>Samorządowiec</b><span>zastępca prezydenta od lipca 2022 roku</span></li>
      </ul>
      <a class="btn btn--plum" href="o-mnie.html">Poznaj moją historię</a>
    </div>
  </div>
</section>

<section class="band" aria-label="Rozmowa z mieszkankami na Rynku">
  <img loading="lazy" src="img/rynek_mieszkancy-1400.webp" srcset="img/rynek_mieszkancy-800.webp 800w, img/rynek_mieszkancy-1400.webp 1400w, img/rynek_mieszkancy-2048.webp 2048w" sizes="100vw" alt="Krystian Werecki rozmawia z mieszkankami na świdnickim Rynku" width="2048" height="1365">
  <div class="wrap"><p class="band__q rv">Samorząd zaczyna się <em>od rozmowy</em></p></div>
</section>

<section class="sec role" id="rola">
  <div class="wrap">
    <div class="sec__head rv"><div><p class="eye">Czym się zajmuję</p><h2>Sprawy ważne na co dzień</h2></div><p>Jako zastępca prezydenta odpowiadam za siedem obszarów miasta. Za każdym stoją konkretne przedsięwzięcia.</p></div>
    <ul class="areas rv">{areas}<li class="areas__cta"><a href="o-mnie.html#praktyka">Zobacz, co z tego wynika</a><span>Szczegóły i liczby na stronie O mnie</span></li></ul>
  </div>
</section>

<section class="nums" aria-label="Liczby">
  <div class="wrap">
    <div class="num"><b><span data-count="173">173</span><sup>mln zł</sup></b><p>{C.NUMBERS[0][1]}</p></div>
    <div class="num"><b><span data-count="11">11</span></b><p>{C.NUMBERS[1][1]}</p></div>
    <div class="num"><b><span data-count="3.7" data-dec="1">3,7</span><sup>tys.</sup></b><p>{C.NUMBERS[2][1]}</p></div>
    <div class="num"><b><span data-count="400">400</span><sup>+</sup></b><p>{C.NUMBERS[3][1]}</p></div>
  </div>
</section>

<section class="sec" id="aktualnosci">
  <div class="wrap">
    <div class="sec__head rv"><div><p class="eye">Aktualności</p><h2>Co słychać w Świdnicy</h2></div><a class="btn btn--line" href="aktualnosci.html">Wszystkie wpisy</a></div>
    <div class="news">
      {ncard(N[0],"ncard ncard--big",sizes="(min-width:1000px) 55vw, 92vw")}
      <div class="news__side">{ncard(N[1],"ncard ncard--row",False,"260px")}{ncard(N[2],"ncard ncard--row",False,"260px")}
        <a class="news__all rv" href="aktualnosci.html"><b>Więcej z miasta</b><span>Rozmowy, wydarzenia i decyzje, o których warto wiedzieć.</span></a></div>
    </div>
  </div>
</section>
{meet()}'''
page("index.html","Krystian Werecki, zastępca prezydenta Świdnicy","Krystian Werecki, zastępca prezydenta Świdnicy. Odpowiada za mieszkania, szkoły, sport, komunikację miejską i odpady.",home,"index.html")

# ---------- O MNIE
steps="".join(f'''<li class="tl__i rv"><div class="tl__pic" style="--pos:{pos}">{img(p,alt,"(min-width:900px) 38vw, 92vw")}</div><div class="tl__txt"><span class="tl__when">{when}</span><h3>{t}</h3><p>{long}</p></div></li>''' for lab,when,t,short,long,p,alt,pos in C.STEPS)
edu="".join(f'<li><b>{b}</b><span>{a}</span></li>' for a,b in C.EDU)
prac="".join(f'<li class="rv"><i>{i:02d}</i><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(C.PRACTICE,1))
funds="".join(f'<li><span>{a}</span><div class="bar"><i style="width:{v/117*100:.0f}%"></i></div><b>{v} mln zł</b></li>' for a,v in C.FUNDS)
sport="".join(f'<div class="num"><b>{a}</b><p>{b}</p></div>' for a,b in C.ABOUT_SPORT)
sph="".join(f'<div>{img(p,a,"(min-width:900px) 30vw, 92vw")}</div>' for p,a in C.SPORT_PHOTOS)
faq="".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in C.FAQ)
about=f'''<section class="hero hero--about">
  <img class="hero__city" src="img/miasto_widok_wieza-1400.webp" srcset="img/miasto_widok_wieza-800.webp 800w, img/miasto_widok_wieza-1400.webp 1400w" sizes="100vw" alt="" width="1400" height="934">
  <div class="wrap">
    <div class="hero__txt"><p class="eye">O mnie</p><h1>Miasto znam <em>z bliska</em></h1><p class="hero__lead">{C.ABOUT_LEAD}</p>
      <div class="hero__cta"><a class="btn btn--main" href="#droga">Zobacz moją drogę</a><a class="btn btn--ghost" href="#spotkanie">Umów spotkanie</a></div></div>
    <div class="hero__fig"><img src="img/portret_koszula-800.webp" srcset="img/portret_koszula-800.webp 800w, img/portret_koszula-1400.webp 1256w" sizes="(min-width:900px) 40vw, 90vw" alt="Krystian Werecki, uśmiechnięty, w białej koszuli" width="1256" height="1673" fetchpriority="high"></div>
  </div>
</section>'''+f'''
<section class="sec">
  <div class="wrap intro">
    <h2 class="rv">{C.INTRO_QUOTE}</h2>
    <div class="rv"><p>{C.HOME_P[0]}</p><p>{C.HOME_P[1]}</p>
      <ul class="edu">{edu}</ul></div>
  </div>
</section>
<section class="sec role" id="droga">
  <div class="wrap">
    <div class="sec__head rv"><div><p class="eye">Droga</p><h2>Pięć ról, jedno miasto</h2></div><p>Każdy etap dołożył coś, z czego korzystam dziś w codziennej pracy dla Świdnicy.</p></div>
    <ol class="tl">{steps}</ol>
  </div>
</section>
<section class="sec" id="praktyka">
  <div class="wrap">
    <div class="sec__head rv"><div><p class="eye">W praktyce</p><h2>Co z tego wynika dla mieszkańców</h2></div><p>{C.PRACTICE_P}</p></div>
    <ul class="prac">{prac}</ul>
  </div>
</section>
<section class="nums nums--funds">
  <div class="wrap">
    <div class="rv"><p class="eye">Fundusze zewnętrzne</p><p class="funds__big">173 <sup>mln zł</sup></p><p class="funds__p">{C.FUNDS_P}</p></div>
    <ul class="funds rv">{funds}</ul>
  </div>
</section>
<section class="sec sec--sport">
  <div class="wrap">
    <div class="sec__head rv"><div><p class="eye">Sport</p><h2>Miasto, które się rusza</h2></div><p>{C.ABOUT_SPORT_P}</p></div>
    {strips([("lodowisko_dzieci","Dzieci na świdnickim lodowisku","30% 50%",1400,934),("basen_letni","Letni basen w Świdnicy","50% 50%",1400,1390),("bieg_meta","Na mecie świdnickiego biegu","70% 40%",1400,934),("medal_bieg","Wręczanie medali młodym sportowcom","80% 40%",1400,934),("curling","Krystian Werecki gra w curling","55% 50%",1400,934),("bieg_zimowy","Zimowy bieg w Świdnicy","35% 40%",1400,934)],"strips--wide")}
    <div class="snums rv">{sport}</div>
  </div>
</section>
<section class="sec role sec--faq">
  <div class="wrap faq">
    <div class="rv"><p class="eye">Pytania</p><h2>Krótko i konkretnie</h2></div>
    <div>{faq}</div>
  </div>
</section>
{meet()}'''
page("o-mnie.html","O mnie. Krystian Werecki",C.ABOUT_BIO,about,"o-mnie.html")

# ---------- AKTUALNOŚCI
news=subhero("Aktualności","Co słychać <em>w Świdnicy</em>","Rozmowy, wydarzenia i decyzje, o których warto wiedzieć.",bg="miasto_widok_wieza")+f'''
<section class="sec">
  <div class="wrap">
    <div class="grid3">{"".join(ncard(n) for n in N)}</div>
  </div>
</section>
{meet("omnie")}'''
page("aktualnosci.html","Aktualności. Krystian Werecki","Aktualności Krystiana Wereckiego, zastępcy prezydenta Świdnicy.",news,"aktualnosci.html")

# ---------- WPIS
P=C.POST
items="".join(f"<li>{x}</li>" for x in P["items"])
post=subhero(f'{P["cat"]} · {P["date"]}',P["title"],P["lead"],bg="miasto_widok_wieza")+f'''
<article class="sec post">
  <div class="wrap">
    <div class="post__img rv">{img("miasto_rynek","Świdnicki Rynek z lotu ptaka","(min-width:900px) 70vw, 92vw",lazy=False,h=1296)}</div>
    <div class="post__body">
      <p>{P["body1"]}</p><h2>{P["h2"]}</h2><ul>{items}</ul><p>{P["body2"]}</p>
      <blockquote>{P["quote"]}<cite>Krystian Werecki</cite></blockquote>
      <p>{P["body3"]}</p>
      <p class="post__src">Źródło: <a href="{P["href"]}">{P["src"]}</a></p>
      <a class="btn btn--line" href="aktualnosci.html">Wróć do aktualności</a>
    </div>
    <aside class="post__fact"><b>{P["fact"][0]}</b><p>{P["fact"][1]}</p></aside>
  </div>
</article>
<section class="sec role"><div class="wrap"><div class="sec__head"><div><p class="eye">Czytaj dalej</p><h2>Inne wpisy</h2></div></div><div class="grid3">{ncard(N[1])}{ncard(N[2])}</div></div></section>'''
page("wpis.html",P["title"]+". Krystian Werecki",P["lead"],post,"aktualnosci.html")

pp=subhero("Informacje","Polityka prywatności","Treść tej strony jest w przygotowaniu.")+'<section class="sec"><div class="wrap"><p>Tutaj znajdzie się informacja o administratorze danych i o tym, jak przetwarzane są dane z formularza kontaktowego.</p></div></section>'
page("polityka-prywatnosci.html","Polityka prywatności. Krystian Werecki","Polityka prywatności strony Krystiana Wereckiego.",pp,"")
