"""The home page of macrolia.app (new design, approved by Jordanka 28.12.2026), one per language.

STAGE says what a visitor can do now; change it here and rebuild, nothing else:
  "sega"        before pre-registration: video + "write to us", no store button
  "registracia" Google Play pre-registration is open: "Pre-register on Google Play"
  "start"       the app is on Google Play: Google Play badge, sticky bar on phones
Every language also gets a flyer address /<lang>/f/ (the printed QR codes): the same page, with
utm_source=flyer on the Google Play link, so installs from the flyer can be counted in the Play Console
without any tracking on the site. A ?partner=CODE on any page is passed on to the Google Play link.
"""
import html, json, os, re

STAGE = "sega"
PACKAGE = "app.macrolia"
FACEBOOK = "https://www.facebook.com/1408598082334308"
INSTAGRAM = "https://www.instagram.com/macrolia.app/"

# Only approved videos (Jordanka's yes). file = assets/video/<file>.mp4 + .jpg (poster); new version = new name.
BROCHURE = {
    "bg": ("broshura-bg-0101", "3:07", 3),
    "en": ("broshura-en-2712", "2:54", 3),
    "de": ("broshura-de-2712", "3:15", 3),
}
# Real-people stories (Bulgarian, approved 27.12; "skoro" ending until the launch). Order = groups in NX/N.
LIFE = {
    "bg": [("desert-bg", "0:34"), ("sled-bebeto-bg", "0:35"), ("godinite-bg", "0:30"), ("vecherya-bg", "0:33"), ("plan-za-utre-bg", "0:41"),
           ("portsiya-bg", "0:30", "Който готви на око", "Без забранени храни. Просто знаете колко ядете.")],
}
GP_BADGE = {"bg": "bg", "de": "de", "en": "en"}  # official badge files in assets/gp/<x>.png; others use en

CSS = """
:root{--bg:#f6f8f4;--paper:#fff;--ink:#17251f;--mut:#56665d;--line:#dfe6df;--brand:#1f5c43;--ac:#2e7d5b;--tint:#e6f2e8;--deep:#163f30;--warm:#e4d4cc;
--body:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Arial,sans-serif}
@media (prefers-color-scheme:dark){:root{--bg:#0f1b17;--paper:#16261f;--ink:#e9f2ec;--mut:#a7b8ad;--line:#25382f;--brand:#7fd3a6;--ac:#6fd29b;--tint:#173026;--deep:#0b2a1f}}
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 var(--body);overflow-x:clip}
img{max-width:100%;height:auto;display:block}
a{color:var(--ac)}
h1,h2,h3{margin:0;text-wrap:balance}
h2{font-size:clamp(28px,4vw,40px);line-height:1.12;font-weight:800;letter-spacing:-.01em}
p{margin:0}
.w{max-width:1120px;margin:0 auto;padding-inline:20px}
section{padding-block:64px}
.kick{font-size:15px;font-weight:700;color:var(--ac);margin-bottom:8px}
.intro{color:var(--mut);max-width:36em;margin-top:12px;font-size:18px}
.btn{display:inline-flex;align-items:center;justify-content:center;text-align:center;gap:10px;min-height:52px;padding:12px 22px;border-radius:14px;font-weight:700;font-size:17px;text-decoration:none}
.btn.pri{background:var(--brand);color:#fff}
.btn.sec{background:rgba(255,255,255,.75);color:var(--brand);border:1.5px solid var(--brand)}
.btn:focus-visible,a:focus-visible,summary:focus-visible,button:focus-visible{outline:3px solid #e07b18;outline-offset:2px}
.tri{width:0;height:0;border-style:solid;border-width:7px 0 7px 12px;border-color:transparent transparent transparent currentColor}
.hero,.bar{--brand:#1f5c43;--ac:#2e7d5b}
.hero{background:linear-gradient(#ead9d1,var(--warm) 60%);color:#17251f;position:relative;overflow:hidden}
.hero .w{display:grid;grid-template-columns:1.1fr .9fr;column-gap:56px;align-items:center;padding-bottom:64px}
.hero header{grid-column:1/-1}
header{display:flex;justify-content:space-between;align-items:center;padding-block:18px;position:relative;z-index:2}
header .logo img{height:30px;width:auto}
details.lang{position:relative;font-size:15px}
details.lang summary{list-style:none;cursor:pointer;color:#3d4a44;border:1px solid rgba(23,37,31,.18);border-radius:999px;padding:6px 14px;background:rgba(255,255,255,.55)}
details.lang summary::-webkit-details-marker{display:none}
details.lang div{position:absolute;right:0;top:calc(100% + 6px);background:#fff;border:1px solid var(--line);border-radius:14px;padding:8px;display:grid;grid-template-columns:1fr 1fr;gap:2px 8px;width:300px;box-shadow:0 12px 30px rgba(0,0,0,.12);z-index:5}
details.lang div a{color:#17251f;text-decoration:none;padding:6px 10px;border-radius:8px}
details.lang div a[aria-current]{background:#e6f2e8;font-weight:700}
.htext{padding-block:24px}
.chip{display:inline-flex;gap:8px;align-items:center;font-size:15px;font-weight:700;color:var(--brand);background:rgba(255,255,255,.7);border-radius:999px;padding:6px 14px}
.hero h1{font-size:clamp(38px,4.8vw,58px);line-height:1.04;font-weight:900;letter-spacing:-.02em;margin-top:18px;color:#163f30}
.hero .lead{font-size:clamp(18px,2vw,21px);color:#3b4a42;max-width:30em;margin:20px 0 28px}
.cta{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.cta .note{flex-basis:100%;font-size:15px;color:#4c5a53}
.cta .note a{color:#1f5c43}
.gp img{height:58px;width:auto}
.hphoto{width:100%;max-width:480px;justify-self:end}
.hphoto img{width:100%;border-radius:28px;box-shadow:0 24px 50px rgba(60,35,25,.22)}
.band{background:var(--deep);color:#eef6f0}
.band .w{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px;padding-block:48px}
.band b{display:block;font-size:22px;line-height:1.25;margin-bottom:6px;color:#fff}
.band p{color:#cfe3d7;font-size:16px}
.vid{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:48px;align-items:center}
.poster{display:block;position:relative;border-radius:24px;overflow:hidden;box-shadow:0 18px 40px rgba(20,50,35,.18);background:#ddd}
.poster img,video.v{width:100%;height:auto;aspect-ratio:9/16;object-fit:cover;display:block;border-radius:inherit}
video.v{border-radius:24px;background:#000}
.bigplay{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:84px;height:84px;border-radius:50%;background:rgba(31,92,67,.92);color:#fff;display:grid;place-items:center;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.bigplay .tri{border-width:14px 0 14px 23px;margin-left:6px}
.play{position:absolute;left:16px;bottom:16px;display:flex;align-items:center;gap:10px;background:#1f5c43;color:#fff;font-weight:700;padding:10px 16px;border-radius:999px}
.screens{margin-top:36px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.screens.n8{grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.scr{margin:0;background:linear-gradient(#e3f1e6,#cfe7d6);border-radius:22px;overflow:hidden;display:flex;flex-direction:column}
.scr img{width:100%;aspect-ratio:540/620;object-fit:cover;object-position:top}
.scr div{background:var(--paper);padding:16px 18px 20px;flex:1}
.scr h3{font-size:19px;line-height:1.25}
.scr p{font-size:15px;color:var(--mut);margin-top:6px}
.nav{display:none;gap:10px;margin-top:10px;justify-content:flex-end}
.nav button{width:48px;height:48px;border-radius:50%;border:1.5px solid var(--brand);background:var(--paper);color:var(--brand);font-size:22px;cursor:pointer}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:32px;counter-reset:s}
.steps div{background:var(--paper);border:1px solid var(--line);border-radius:20px;padding:24px}
.steps div::before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#1f5c43;color:#fff;font-weight:800;margin-bottom:14px}
.steps b{display:block;font-size:19px;line-height:1.3;margin-bottom:6px}
.steps p{color:var(--mut);font-size:16px}
.life{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:16px;margin-top:32px}
.life small{display:block;font-size:14px;font-weight:700;color:var(--ac);margin-top:14px}
.life q{display:block;font-weight:700;font-size:17px;line-height:1.35;margin-top:4px}
.ainote{font-size:14px;color:var(--mut);margin-top:16px}
.who{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.who>div{flex:1 1 300px}
.who div{background:var(--paper);border:1px solid var(--line);border-radius:18px;padding:20px 22px}
.who small{display:block;font-size:14px;font-weight:700;color:var(--ac);margin-bottom:6px}
.who q{font-size:19px;line-height:1.35;font-weight:700}
:lang(fr) q{quotes:"«\\202F" "\\202F»"}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.card{background:var(--paper);border:1px solid var(--line);border-radius:20px;padding:26px}
.card h3{font-size:22px;margin-bottom:8px}
.card p{color:var(--mut)}
.card p+p{margin-top:8px}
details.q{border-bottom:1px solid var(--line);padding-block:6px}
details.q summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:16px;font-weight:700;font-size:18px;padding-block:12px;min-height:44px}
details.q summary::-webkit-details-marker{display:none}
details.q summary::after{content:"+";color:var(--ac);font-size:24px;line-height:1}
details.q[open] summary::after{content:"–"}
details.q p{color:var(--mut);padding-bottom:14px;max-width:44em}
.faq details,.faq h2{max-width:800px}
footer{background:var(--deep);color:#cfe3d7;padding-block:48px;font-size:15px}
footer .w{display:grid;gap:22px}
footer a{color:#fff}
.fgrid{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:28px;align-items:start}
.fcol{display:flex;flex-direction:column;align-items:flex-start}
.fcol b{color:#fff;font-size:15px;margin-bottom:4px}
.fcol a{padding-block:7px;line-height:1.3}
.flogo img{height:28px;width:auto;filter:brightness(0) invert(1)}
.disc{font-size:14px;color:#a9c5b6;max-width:52em}
.bar{display:none}
@media (max-width:820px){
 body.start footer{padding-bottom:110px}
 body.start.past .bar{display:flex;position:fixed;inset:auto 0 0 0;z-index:9;background:rgba(255,255,255,.96);border-top:1px solid var(--line);padding:10px 16px calc(10px + env(safe-area-inset-bottom,0px));gap:12px;align-items:center;justify-content:space-between;box-shadow:0 -6px 20px rgba(0,0,0,.08)}
 .bar span{font-size:14px;color:#3b4a42;line-height:1.3}
 .bar img{height:46px;width:auto}
 section{padding-block:48px}
 .hero .w{grid-template-columns:1fr;gap:0;padding-bottom:0}
 .hero header{padding-block:14px 18px}
 .htext{padding-block:6px 4px}
 .hero h1{margin-top:14px;font-size:clamp(30px,8.4vw,40px)}
 .hero h1 span{display:block}
 .hero .lead{margin:14px 0 22px}
 .cta .btn{flex:1 1 100%}
 .start .cta .gp{flex:1 1 100%;display:flex;justify-content:center}
 .gp img{height:66px}
 .start .cta .btn{min-height:46px;font-size:16px;border-width:1px}
 .hphoto{max-width:none;margin-inline:-20px;width:calc(100% + 40px);margin-top:18px}
 .hphoto img{border-radius:0;box-shadow:none;-webkit-mask-image:linear-gradient(transparent,#000 18%);mask-image:linear-gradient(transparent,#000 18%)}
 .band .w{grid-template-columns:1fr;gap:22px}
 .vid{grid-template-columns:1fr;gap:24px}
 .vid .poster,.vid video.v{max-width:300px;margin-inline:auto;width:100%}
 .vid>div{order:-1}
 .screens{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;margin-inline:-20px;padding-inline:20px;scrollbar-width:none;align-items:stretch}
 .screens::-webkit-scrollbar{display:none}
 .scr{flex:0 0 78%;scroll-snap-align:center}
 .scr div{padding:14px 16px 16px}
 .nav{display:flex}
 .steps,.two{grid-template-columns:1fr}
 .life{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:14px;margin-inline:-20px;padding-inline:20px;scrollbar-width:none}
 .life>div{flex:0 0 62%;scroll-snap-align:center}
 .who{gap:10px}.who div{padding:16px 18px}
 .play{left:8px;bottom:8px;padding:6px 10px;font-size:13px}
 .fgrid{grid-template-columns:1fr 1fr;gap:24px 16px}.fgrid .flogo{grid-column:1/-1}
 details.lang div{width:260px}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

JS = """
(()=>{
const box=document.getElementById('scr');
if(box){const step=d=>{const c=box.children[0];box.scrollBy({left:d*(c.offsetWidth+14),behavior:'smooth'})};
document.getElementById('prev').onclick=()=>step(-1);document.getElementById('next').onclick=()=>step(1);
box.addEventListener('keydown',e=>{if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)})}
document.addEventListener('click',e=>{const a=e.target.closest('a[data-video]');if(!a)return;e.preventDefault();
 const v=document.createElement('video');v.src=a.getAttribute('href');v.poster=a.querySelector('img').src;v.controls=true;v.playsInline=true;v.className='v';a.replaceWith(v);v.play().catch(()=>{})});
document.addEventListener('play',e=>{document.querySelectorAll('video').forEach(o=>{if(o!==e.target)o.pause()})},true);
const cta=document.querySelector('.hero .cta');
if(document.body.classList.contains('start')&&cta&&'IntersectionObserver' in window){
 new IntersectionObserver(es=>{for(const e of es)document.body.classList.toggle('past',!e.isIntersecting&&e.boundingClientRect.top<0)}).observe(cta)}
const y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
// a partner code in the address (?partner=CODE) goes on to Google Play, where the app reads it
const p=new URLSearchParams(location.search).get('partner');
if(p&&/^[A-Za-z0-9_-]{2,32}$/.test(p))document.querySelectorAll('a[href*="play.google.com"]').forEach(a=>{
 const u=new URL(a.href);const r=new URLSearchParams(u.searchParams.get('referrer')||'utm_source=site');r.set('partner',p);u.searchParams.set('referrer',r.toString());a.href=u.toString()});
})();
"""


def french(lang, page):
    """Typography in text and in visible attributes (title, alt, aria-label, meta content), never in CSS or JS:
    fr and it get the curly apostrophe ’; fr also gets a narrow no-break space before : ; ? ! and no-break spaces inside « »."""
    if lang not in ("fr", "it"):
        return page
    def typo(t):
        t = t.replace("&#x27;", "’").replace("'", "’")
        if lang == "fr":
            t = re.sub(r" ([:;?!])", " \\1", t)
            t = t.replace("« ", "« ").replace(" »", " »")
        return t
    def chunk(c):
        c = re.sub(r">[^<]+<", lambda m: typo(m.group(0)), c)
        return re.sub(r'((?:alt|aria-label|content|title)=")([^"]*)(")', lambda m: m.group(1) + typo(m.group(2)) + m.group(3), c)
    parts = re.split(r"(<(?:script|style)[^>]*>.*?</(?:script|style)>)", page, flags=re.S)
    return "".join(p if i % 2 else chunk(p) for i, p in enumerate(parts))


def esc(s):
    return html.escape(s, quote=True)


def play_url(source):
    return f"https://play.google.com/store/apps/details?id={PACKAGE}&referrer=utm_source%3D{source}"


def build_home(lang, langs, N, T, H, PRIV, email, depth, flyer=False):
    """depth = folder depth of the page (0 = root English, 1 = /bg/, 2 = /bg/f/)."""
    h, n, t = H[lang], N[lang], T[lang]
    up = "../" * depth
    home_dir = langs[lang]["dir"]
    img = f"{up}img/{lang}/"
    gp = f"{up}img/gp-{GP_BADGE.get(lang, 'en')}.png"
    purl = play_url("flyer" if flyer else "site")
    mail = f'<a href="mailto:{email}?subject=Macrolia">{email}</a>'
    bro = BROCHURE.get(lang)
    life = LIFE.get(lang)

    # language menu: the same kind of page in every language
    sub = "f/" if flyer else ""
    links = "".join(f'<a href="{up}{c["dir"]}{sub}" hreflang="{l}" lang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{c["name"]}</a>'
                    for l, c in langs.items())

    if STAGE == "sega":
        first = (f'<a class="btn pri" href="#video"><span class="tri"></span>{esc(h["cta_video"].format(d=bro[2]))}</a>' if bro
                 else f'<a class="btn pri" href="#screens">{esc(h["cta_screens"])}</a>')
        cta = first + f'<span class="note">{esc(h["note_sega"]).replace(esc("{mail}"), mail).replace("{mail}", mail)}</span>'
    elif STAGE == "registracia":
        second = (f'<a class="btn sec" href="#video"><span class="tri"></span>{esc(h["cta_video_short"])}</a>' if bro
                  else f'<a class="btn sec" href="#screens">{esc(h["cta_screens"])}</a>')
        cta = f'<a class="btn pri" href="{purl}">{esc(h["cta_reg"])}</a>' + second + f'<span class="note">{esc(h["note_reg"])}</span>'
    else:
        second = (f'<a class="btn sec" href="#video"><span class="tri"></span>{esc(h["cta_video_short"])}</a>' if bro
                  else f'<a class="btn sec" href="#screens">{esc(h["cta_screens"])}</a>')
        cta = (f'<a class="gp" href="{purl}"><img src="{gp}" alt="{esc(h["gp_alt"])}" width="150" height="58"></a>' + second +
               f'<span class="note">{esc(h["note_start"])}</span>')

    band = "".join(f"<div><b>{esc(a)}</b><p>{esc(b)}</p></div>" for a, b in h["band"])

    video = ""
    if bro:
        f, dur, _ = bro
        video = f"""<section id="video"><div class="w vid">
  <a class="poster" href="{up}video/{f}.mp4" data-video aria-label="{esc(h['vid_aria'])}: {esc(h['vid_h'])}"><img src="{up}video/{f}.jpg" alt="" width="540" height="960" loading="lazy"><span class="bigplay" aria-hidden="true"><span class="tri"></span></span><span class="play">{dur}</span></a>
  <div><div class="kick">{esc(h['vid_kick'])}</div><h2>{esc(h['vid_h'])}</h2><p class="intro">{esc(h['vid_p'])}</p></div>
</div></section>
"""

    scr = "".join(f'<figure class="scr"><img src="{img}s{i + 1}.webp" alt="{esc(h["scr_alt"].format(t=a))}" width="540" height="760" loading="lazy"><div><h3>{esc(a)}</h3><p>{esc(b)}</p></div></figure>'
                  for i, (a, b) in enumerate(h["S"]))

    s1 = h["step1_now"] if STAGE == "start" else h["step1_soon"]
    steps = f'<div><b>{esc(s1)}</b><p>{esc(h["step1_p"])}</p></div>' + "".join(f"<div><b>{esc(a)}</b><p>{esc(b)}</p></div>" for a, b in h["steps"])

    if life:
        cards = "".join(f'<div><a class="poster" href="{up}video/{v}.mp4" data-video aria-label="{esc(h["play_aria"].format(t=g[0]))}"><img src="{up}video/{v}.jpg" alt="" width="540" height="960" loading="lazy"><span class="play"><span class="tri"></span>{d}</span></a><small>{esc(g[0])}</small><q>{esc(g[1])}</q></div>'
                        for (v, d, *x), g in zip(life, list(n["groups"]) + [tuple(e[2:]) for e in life[len(n["groups"]):]]))
        who = f'<div class="life">{cards}</div><p class="ainote">{esc(h["ainote"])}</p>'
    else:
        who = '<div class="who">' + "".join(f"<div><small>{esc(a)}</small><q>{esc(b)}</q></div>" for a, b in n["groups"]) + "</div>"

    # data: the app's sentence first, then no sign-up, then what goes to the server, then backup
    pt, ps = PRIV[lang]
    first_s, rest = ps.split(". ", 1)
    old = re.split(r"(?<=[.!;])\s+", n["data"])
    no_reg = h["no_reg"] or old[1]
    backup = h["backup"] or old[-1]
    data = f"{first_s}. {no_reg} {rest} {backup}"

    faq = []
    when = n["faq"][0]
    if STAGE == "sega":
        faq.append((when[0], when[1].replace("Пишете ни", f"Пишете ни на {email}") if lang == "bg" else when[1], lang != "bg"))
    elif STAGE == "registracia":
        faq.append((when[0], h["when_reg"]))
    faq.append(h["food"])
    faq.append(n["faq"][1])
    bq, ba = n["faq"][2]
    faq.append((bq, ba.rsplit(". ", 1)[0] + "."))  # without "That's why the numbers are accurate."
    faq.append(n["faq"][3])
    mail = f' <a href="mailto:{email}?subject=Macrolia">{email}</a>'
    faqh = "".join(f'<details class="q"><summary>{esc(f[0])}</summary><p>{esc(f[1])}{mail if f[2:] and f[2] else ""}</p></details>' for f in faq)

    uil = "https://upliftinlife.com/" + ("" if lang == "de" else f"{lang}/")
    impressum = uil + "impressum/"
    foot = f"""<footer><div class="w">
  <div class="fgrid">
    <div class="flogo"><img src="{up}img/logo.png" alt="Macrolia" width="152" height="30" loading="lazy"><p class="disc" style="margin-top:12px">© <span id="yr">2026</span> Macrolia · Uplift in Life, {esc(h['place'])}</p></div>
    <nav class="fcol" aria-label="{esc(h['follow'])}"><b>{esc(h['follow'])}</b><a href="{FACEBOOK}" rel="noopener">Facebook</a><a href="{INSTAGRAM}" rel="noopener">Instagram</a></nav>
    <nav class="fcol" aria-label="{esc(h['legal'])}"><b>{esc(h['legal'])}</b><a href="{up}{home_dir}privacy/">{esc(t['privacy'])}</a><a href="{up}{home_dir}terms/">{esc(t['terms'])}</a><a href="{impressum}">Impressum</a></nav>
    <nav class="fcol" aria-label="{esc(h['contact'])}"><b>{esc(h['contact'])}</b><a href="mailto:{email}">{email}</a><a href="{uil}">Uplift in Life</a></nav>
  </div>
  <p class="disc">{esc(t['disclaimer'])} {esc(h['photo_note'])}</p>
</div></footer>"""

    bar = f'<div class="bar"><span>{h["bar"]}</span><a href="{purl}"><img src="{gp}" alt="{esc(h["gp_alt"])}" width="119" height="46"></a></div>' if STAGE == "start" else ""

    canon = home_dir
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="https://macrolia.app/{c["dir"]}">' for l, c in langs.items())
    alt += '<link rel="alternate" hreflang="x-default" href="https://macrolia.app/">'
    robots = '<meta name="robots" content="noindex">' if flyer else ""
    return french(lang, f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(h['title'])}</title>
<meta name="description" content="{esc(h['desc'])}">
<link rel="canonical" href="https://macrolia.app/{canon}">
{robots}{alt}
<link rel="icon" type="image/png" href="{up}img/icon-192.png">
<link rel="apple-touch-icon" href="{up}img/icon-192.png">
<meta name="theme-color" content="#e4d4cc">
<meta property="og:title" content="{esc(h['title'])}">
<meta property="og:description" content="{esc(h['desc'])}">
<meta property="og:image" content="https://macrolia.app/img/og-{lang}.png">
<meta property="og:url" content="https://macrolia.app/{canon}">
<link rel="preload" as="image" href="{img}hero-m.jpg" media="(max-width:820px)">
<link rel="stylesheet" href="{up}home.css">
</head>
<body class="{STAGE}">

<div class="hero">
  <div class="w">
    <header><a class="logo" href="{up}{home_dir}"><img src="{up}img/logo.png" alt="Macrolia" width="152" height="30"></a><details class="lang"><summary>🌐 {langs[lang]['name']} ▾</summary><div>{links}</div></details></header>
    <div class="htext">
      <span class="chip">{esc(h['chip'])}</span>
      <h1><span>{esc(n['h1a'])}</span> <span>{esc(n['h1b'])}</span></h1>
      <p class="lead">{esc(n['lead'])}</p>
      <div class="cta">{cta}</div>
    </div>
    <picture class="hphoto">
      <source media="(min-width:821px)" srcset="{img}hero-d.jpg" width="780" height="924">
      <img src="{img}hero-m.jpg" alt="{esc(h['hero_alt'])}" width="900" height="800">
    </picture>
  </div>
</div>

<div class="band"><div class="w">{band}</div></div>

{video}<section id="screens"{' style="padding-top:0;padding-bottom:40px"' if bro else ' style="padding-bottom:40px"'}><div class="w">
  <div class="kick">{esc(h['scr_kick'])}</div>
  <h2>{esc(h['scr_h'])}</h2>
  <div class="screens{" n8" if len(h["S"]) == 8 else ""}" id="scr" tabindex="0">{scr}</div>
  <div class="nav"><button type="button" id="prev" aria-label="{esc(h['prev'])}">‹</button><button type="button" id="next" aria-label="{esc(h['next'])}">›</button></div>
</div></section>

<section style="background:var(--tint)"><div class="w">
  <h2>{esc(h['steps_h'])}</h2>
  <div class="steps">{steps}</div>
</div></section>

<section><div class="w">
  <div class="kick">{esc(h['who_kick'])}</div>
  <h2>{esc(n['who_h'])}</h2>
  {who}
</div></section>

<section style="padding-top:0"><div class="w two">
  <div class="card"><h3>{esc(pt)}</h3><p>{esc(data)}</p></div>
  <div class="card"><h3>{esc(n['sub_h'])}</h3><p>{esc(n['sub'])}</p><p>{esc(n['langs'])}</p></div>
</div></section>

<section style="padding-top:0"><div class="w faq">
  <h2 style="margin-bottom:16px">{esc(n['faq_h'])}</h2>
  {faqh}
</div></section>

{foot}
{bar}
<script>{JS.strip()}</script>
</body>
</html>
""")
