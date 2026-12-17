import json, html, os, sys, shutil
from PIL import Image
E = html.escape
SRC = '/mnt/user-data/uploads/Downloads/'

OUT = os.environ.get('OUT', '/home/claude')
MOIS = ['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']
import datetime
_d = datetime.date.today(); DATE = f'{MOIS[_d.month-1]} {_d.year}'

def img(site, src, name, w=1400, crop=None, q=82):
    os.makedirs(f'{OUT}/{site}/img', exist_ok=True)
    if src.startswith('http') and os.environ.get('HOTLINK'):
        return src  # GitHub Pages : photo liée directement
    if src.startswith('http'):
        # Les artifacts Claude n'affichent que leurs propres fichiers : on télécharge la photo.
        import urllib.request, io
        req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'})
        im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=30).read()))
    else:
        im = Image.open(SRC + src)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
    else:
        im = im.convert('RGB')
    if crop: im = im.crop(crop)
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(f'{OUT}/{site}/img/{name}.jpg', 'JPEG', quality=q, optimize=True, progressive=True)
    return f'img/{name}.jpg'

def tel(p):
    d = p.replace(' ', '').replace('.', '')
    return '+33' + d[1:] if d.startswith('0') else d

def build(s):
    site = s['slug']
    os.makedirs(f'{OUT}/{site}', exist_ok=True)
    I = {k: img(site, v[0], k, *v[1:]) if isinstance(v, list) else img(site, v, k) for k, v in s['images'].items()}
    c = s['colors']
    f1, f2 = s['fonts']
    furl = f1.replace(' ', '+') + ':ital,wght@0,400;0,500;0,600;1,400&family=' + f2.replace(' ', '+') + ':wght@400;500;600'
    phones = s['phones']
    out = []
    a = out.append
    a(f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer"><title>{E(s['name'])}</title><meta name="claude:search" content="Maquette de démonstration du site internet de {E(s['name'])} ({E(s['tagline'])}) : présentation, offre, photos, horaires et formulaire de contact."><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family={furl}&display=swap" rel="stylesheet">
<style>
/* VOICE {E(s['voice'])}
   IDEA the house's own photographs, shown large and edited like a printed brochure
   PICTURE their real photos: hero collage, product rows, gallery
   COLOUR {c['bg']} ground, {c['deep']} deep, {c['acc']} accent
   TYPE {f1} + {f2}
   LAYOUT hero split text / photo collage; facts strip; alternating photo rows; offer grid; colour band; gallery; visit and form; phone stacks */
:root{{color-scheme:light dark;--bg:light-dark({c['bg']},{c['bgd']});--ink:light-dark({c['ink']},{c['inkd']});--paper:light-dark({c['paper']},{c['paperd']});--deep:{c['deep']};--acc:{c['acc']};--acc2:light-dark({c['acc2']},{c['acc']});--line:light-dark({c['line']},{c['lined']});--mute:light-dark({c['mute']},{c['muted']})}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:76px}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 "{f2}",system-ui,sans-serif;overflow-x:clip}}
h1,h2,h3{{font-family:"{f1}",Georgia,serif;font-weight:500;line-height:1.05;letter-spacing:-.01em;text-wrap:balance;margin:0}}
img{{max-width:100%;display:block}}a{{color:inherit}}
.band{{padding:clamp(44px,6vw,96px) max(5vw,16px)}}.wrap{{max-width:1240px;margin:0 auto}}
.rule{{display:block;width:56px;height:2px;background:var(--acc);margin:0 0 18px}}
.btn{{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:0 24px;border-radius:{s.get('radius','999px')};font:500 16px "{f2}",sans-serif;text-decoration:none;white-space:nowrap;border:1.5px solid var(--acc);cursor:pointer}}
.fill{{background:var(--acc);color:{c['accink']}}}.ghost{{background:transparent;color:inherit}}
:focus-visible{{outline:3px solid var(--acc);outline-offset:3px}}
.ph{{overflow:hidden;background:var(--paper)}}.ph img{{width:100%;height:100%;object-fit:cover}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
</style></head><body>''')
    # nav
    nav = ''.join(f'<a class="l" href="#{i}">{E(t)}</a>' for i, t in s['nav'])
    a(f'''<style>
.demo{{background:var(--acc);color:{c['accink']};font-size:14px;text-align:center;padding:8px 16px}}
nav{{position:sticky;top:0;z-index:10;background:var(--deep);color:#fff}}
nav .wrap{{display:flex;align-items:center;gap:24px;flex-wrap:wrap;padding:13px max(5vw,16px)}}
.logo{{font-family:"{f1}",serif;font-size:23px;text-decoration:none;margin-right:auto;line-height:1.05}}
.logo small{{display:block;font-family:"{f2}",sans-serif;font-size:11.5px;letter-spacing:.12em;color:var(--acc);margin-top:3px}}
nav a.l{{text-decoration:none;font-size:15px;opacity:.88}}nav a.l:hover{{opacity:1;color:var(--acc)}}
@media(max-width:860px){{nav a.l{{display:none}}}}
</style>
<div class="demo">Maquette de démonstration réalisée avec vos photos et vos textes — ce n'est pas le site officiel.</div>
<nav><div class="wrap"><a class="logo" href="#top">{E(s['name'])}<small>{E(s['tagline'])}</small></a>{nav}<a class="btn fill" style="min-height:42px;padding:0 18px" href="{s['cta'][1]}">{E(s['cta'][0])}</a></div></nav>''')
    # hero
    h = s['hero']
    small = ''.join(f'<div class="ph hs"><img src="{I[k]}" alt="{E(t)}"></div>' for k, t in h['small'])
    a(f'''<style>
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:clamp(24px,4.5vw,64px);align-items:center}}
.hero h1{{font-size:clamp(42px,6vw,78px)}}.hero h1 em{{font-style:italic;color:var(--acc2)}}
.hero p{{font-size:clamp(17px,1.5vw,19px);max-width:48ch;color:var(--mute);margin:20px 0 28px}}
.hero .ctas{{display:flex;flex-wrap:wrap;gap:12px}}
.col{{display:grid;grid-template-columns:1.6fr 1fr;grid-template-rows:1fr 1fr;gap:12px;height:clamp(360px,44vw,560px)}}
.col .hm{{grid-row:span 2;border-radius:{s.get('pr','18px')}}}.col .hs{{border-radius:{s.get('pr','18px')}}}
@media(max-width:820px){{.hero .wrap{{grid-template-columns:1fr}}.col{{height:auto;grid-template-rows:auto}}.col .hm{{grid-row:auto;grid-column:span 2;aspect-ratio:4/3}}.col .hs{{aspect-ratio:1}}}}
</style>
<header class="band hero" id="top"><div class="wrap"><div><span class="rule"></span><h1>{h['h1']}</h1><p>{E(h['sub'])}</p>
<div class="ctas"><a class="btn fill" href="{h['b1'][1]}">{E(h['b1'][0])}</a><a class="btn ghost" href="{h['b2'][1]}">{E(h['b2'][0])}</a></div></div>
<div class="col"><div class="ph hm"><img src="{I[h['main'][0]]}" alt="{E(h['main'][1])}"></div>{small}</div></div></header>''')
    # facts
    facts = ''.join(f'<div class="f"><b>{E(b)}</b><span>{E(t)}</span></div>' for b, t in s['facts'])
    a(f'''<style>.facts{{background:var(--deep);color:#fff;padding-block:clamp(26px,3vw,40px)}}
.facts .wrap{{display:grid;grid-template-columns:repeat({len(s['facts'])},minmax(0,1fr));gap:20px}}
.f b{{display:block;font-family:"{f1}",serif;font-weight:600;font-size:clamp(26px,3vw,38px);line-height:1.1;color:var(--acc)}}.f span{{font-size:15px;opacity:.85}}
@media(max-width:760px){{.facts .wrap{{grid-template-columns:1fr 1fr}}}}</style>
<section class="band facts"><div class="wrap">{facts}</div></section>''')
    # rows
    rows = ''
    for r in s['rows']:
        tags = ''.join(f'<li>{E(t)}</li>' for t in r.get('tags', []))
        rows += f'<div class="row"><div class="ph rp" style="aspect-ratio:{r.get("ratio","4/3")}"><img src="{I[r["img"]]}" alt="{E(r["alt"])}" loading="lazy" style="object-position:{r.get("pos","center")}"></div><div><h3>{E(r["t"])}</h3><p>{E(r["p"])}</p>{"<ul>"+tags+"</ul>" if tags else ""}</div></div>'
    a(f'''<style>#{s['rows_id']} h2{{font-size:clamp(36px,4.6vw,56px)}}.lead{{max-width:60ch;color:var(--mute);margin:12px 0 44px}}
.row{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(22px,4.5vw,64px);align-items:center;margin-bottom:clamp(38px,5vw,72px)}}
.row:nth-child(even) .rp{{order:2}}.rp{{border-radius:{s.get('pr','18px')};max-height:520px}}
.row h3{{font-size:clamp(30px,3.4vw,42px);margin-bottom:12px}}.row p{{margin:0}}
.row ul{{list-style:none;margin:18px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}}.row li{{border:1px solid var(--line);background:var(--paper);border-radius:999px;padding:6px 14px;font-size:15px}}
@media(max-width:760px){{.row{{grid-template-columns:1fr}}.row:nth-child(even) .rp{{order:0}}}}</style>
<section class="band" id="{s['rows_id']}"><div class="wrap"><span class="rule"></span><h2>{E(s['rows_title'])}</h2><p class="lead">{E(s['rows_lead'])}</p><div>{rows}</div></div></section>''')
    # cards (products)
    if s.get('cards'):
        cd = s['cards']
        items = ''
        for it in cd['items']:
            specs = ''.join(f'<dt>{E(x)}</dt><dd>{E(y)}</dd>' for x, y in it.get('specs', []))
            im = f'<div class="ci" style="background:{cd.get("imgbg","var(--paper)")}"><img src="{I[it["img"]]}" alt="{E(it["name"])}" style="object-fit:{cd.get("fit","cover")}"></div>' if it.get('img') else ''
            items += f'<article class="cd">{im}<div class="ct"><span class="k">{E(it.get("k",""))}</span><h3>{E(it["name"])}</h3><p>{E(it["p"])}</p>{"<dl>"+specs+"</dl>" if specs else ""}</div></article>'
        a(f'''<style>#{cd['id']}{{background:var(--paper);border-block:1px solid var(--line)}}#{cd['id']} h2{{font-size:clamp(36px,4.6vw,56px)}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,{cd.get('min','280px')}),1fr));gap:20px;margin-top:34px}}
.cd{{background:var(--bg);border:1px solid var(--line);border-radius:{s.get('pr','18px')};overflow:hidden;display:grid;grid-template-rows:auto 1fr}}
.ci{{height:{cd.get('h','240px')};display:grid;place-items:center;overflow:hidden}}.ci img{{width:100%;height:100%}}
.ct{{padding:20px 22px 24px;display:grid;gap:8px;align-content:start}}.ct .k{{font-size:13px;letter-spacing:.06em;color:var(--acc2);font-weight:600}}
.ct h3{{font-size:28px}}.ct p{{margin:0;font-size:16px}}
.ct dl{{display:grid;grid-template-columns:auto 1fr;gap:3px 14px;font-size:14.5px;margin:8px 0 0;padding-top:10px;border-top:1px solid var(--line)}}.ct dt{{color:var(--mute)}}.ct dd{{margin:0}}</style>
<section class="band" id="{cd['id']}"><div class="wrap"><span class="rule"></span><h2>{E(cd['title'])}</h2><p class="lead" style="margin-bottom:0">{E(cd['lead'])}</p><div class="cards">{items}</div>{('<p style="font-size:14px;color:var(--mute);margin-top:18px">'+E(cd['note'])+'</p>') if cd.get('note') else ''}</div></section>''')
    # band
    b = s['band']
    bl = ''.join(f'<li>{E(x)}</li>' for x in b['list'])
    a(f'''<style>#{b['id']}{{background:var(--deep);color:#fff}}#{b['id']} .wrap{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4.5vw,64px);align-items:center}}
#{b['id']} h2{{font-size:clamp(36px,4.6vw,56px)}}#{b['id']} p{{opacity:.88;font-size:18px;max-width:52ch}}
.bl{{list-style:none;padding:0;margin:22px 0 26px;display:grid;gap:10px}}.bl li{{padding:12px 16px;border-left:3px solid var(--acc);background:rgba(255,255,255,.07)}}
.bp{{border-radius:{s.get('pr','18px')};aspect-ratio:{b.get('ratio','4/5')};max-height:620px}}
@media(max-width:820px){{#{b['id']} .wrap{{grid-template-columns:1fr}}}}</style>
<section class="band" id="{b['id']}"><div class="wrap"><div><span class="rule"></span><h2>{E(b['t'])}</h2><p>{E(b['p'])}</p><ul class="bl">{bl}</ul><a class="btn fill" href="{b['btn'][1]}">{E(b['btn'][0])}</a></div><div class="ph bp"><img src="{I[b['img']]}" alt="{E(b['alt'])}" loading="lazy"></div></div></section>''')
    # gallery
    if s.get('gallery'):
        g = ''.join(f'<figure class="ph gi g{i%5}"><img src="{I[k]}" alt="{E(t)}" loading="lazy"></figure>' for i, (k, t) in enumerate(s['gallery']))
        a(f'''<style>#galerie h2{{font-size:clamp(34px,4.4vw,52px);margin-bottom:28px}}
.gal{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-rows:220px;gap:12px}}.gi{{margin:0;border-radius:{s.get('pr','14px')}}}
.g0{{grid-row:span 2}}.g3{{grid-column:span 2}}
@media(max-width:760px){{.gal{{grid-template-columns:1fr 1fr;grid-auto-rows:180px}}.g3{{grid-column:span 2}}}}</style>
<section class="band" id="galerie"><div class="wrap"><span class="rule"></span><h2>{E(s.get('gallery_title','En images'))}</h2><div class="gal">{g}</div></div></section>''')
    # visit
    v = s['visit']
    shops = ''
    for sh in v['shops']:
        hrs = ''.join(f'<tr><td>{E(d)}</td><td>{E(x)}</td></tr>' for d, x in sh['hours'])
        ph = ' · '.join(f'<a href="tel:{tel(p)}">{E(p)}</a>' for p in sh['phones'])
        im = f'<div class="ph si"><img src="{I[sh["img"]]}" alt="{E(sh["name"])}" loading="lazy"></div>' if sh.get('img') else ''
        shops += f'<article class="shop">{im}<div class="st"><h3>{E(sh["name"])}</h3><p>{E(sh["addr"])}</p><p>{ph}</p><table><tbody>{hrs}</tbody></table>{("<p class=n>"+E(sh["note"])+"</p>") if sh.get("note") else ""}<a class="btn ghost" style="min-height:44px;margin-top:6px" href="https://www.google.com/maps/search/?api=1&query={E(sh["addr"].replace(" ","+"))}">Itinéraire</a></div></article>'
    opts = ''.join(f'<option>{E(o)}</option>' for o in s['form'])
    a(f'''<style>#visite h2{{font-size:clamp(34px,4.4vw,52px)}}
.shops{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:20px;margin:30px 0 44px}}
.shop{{background:var(--paper);border:1px solid var(--line);border-radius:{s.get('pr','18px')};overflow:hidden;display:grid;grid-template-columns:{'minmax(0,.9fr) minmax(0,1.1fr)' if any(x.get('img') for x in v['shops']) else '1fr'}}}
.si{{min-height:100%}}.st{{padding:22px}}.st h3{{font-size:28px;margin-bottom:6px}}.st p{{margin:0 0 6px}}.n{{font-size:14px;color:var(--mute)}}
table{{border-collapse:collapse;width:100%;margin:10px 0;font-size:15.5px}}td{{padding:7px 0;border-bottom:1px solid var(--line)}}td:last-child{{text-align:right;white-space:nowrap}}
.ctc{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:clamp(24px,4vw,56px);align-items:start}}
form{{display:grid;gap:12px;background:var(--paper);border:1px solid var(--line);padding:24px;border-radius:{s.get('pr','18px')}}}
label{{font-weight:500;font-size:15px}}input,textarea,select{{width:100%;font:16px "{f2}",sans-serif;padding:12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.msg{{color:#3f7d3c;min-height:1.4em;font-size:15px}}
@media(max-width:820px){{.ctc{{grid-template-columns:1fr}}.shop{{grid-template-columns:1fr}}.si{{aspect-ratio:16/10}}}}@media(max-width:480px){{.two{{grid-template-columns:1fr}}}}</style>
<section class="band" id="visite"><div class="wrap"><span class="rule"></span><h2>{E(v['title'])}</h2><div class="shops">{shops}</div>
<div class="ctc" id="contact"><div><h2 style="font-size:clamp(30px,3.6vw,42px)">{E(v['ct'])}</h2><p style="color:var(--mute)">{E(v['cp'])}</p><p>Email : <a href="mailto:{E(s['email'])}">{E(s['email'])}</a></p></div>
<form id="f"><div class="two"><div><label for="nom">Nom *</label><input id="nom" required autocomplete="name"></div><div><label for="tel">Téléphone *</label><input id="tel" type="tel" required autocomplete="tel"></div></div>
<div><label for="mail">Email</label><input id="mail" type="email" autocomplete="email"></div><div><label for="obj">Votre demande</label><select id="obj">{opts}</select></div>
<div><label for="txt">Message *</label><textarea id="txt" rows="4" required></textarea></div><button class="btn fill" type="submit">Envoyer</button><div class="msg" id="msg" role="status"></div></form></div></div></section>''')
    loi = '<span style="width:100%;opacity:.75">L\'abus d\'alcool est dangereux pour la santé, à consommer avec modération.</span>' if s.get('alcool') else ''
    a(f'''<style>footer{{background:var(--deep);color:#fff;font-size:14px}}footer .wrap{{display:flex;flex-wrap:wrap;gap:12px 36px;justify-content:space-between}}</style>
<footer class="band" style="padding-block:40px"><div class="wrap"><span>{E(s['name'])} · {E(s['tagline'])}</span><span>Maquette de démonstration, {DATE} · photos et textes : {E(s['name'])}</span>{loi}</div></footer>
<script>{{document.getElementById('f').addEventListener('submit',e=>{{e.preventDefault();document.getElementById('msg').textContent="Merci ! (Maquette : ce formulaire n'envoie rien pour l'instant.)"}})}}</script></body></html>''')
    open(f'{OUT}/{site}/index.html', 'w', encoding='utf-8').write('\n'.join(out))
    files = [{'as': 'index.html', 'path': f'{OUT}/{site}/index.html'}] + [{'as': p, 'path': f'{OUT}/{site}/{p}'} for p in sorted(set(I.values())) if not p.startswith('http')]
    json.dump(files, open(f'{OUT}/{site}/files.json', 'w'))
    print(site, len(files), 'files')

for s in json.load(open(sys.argv[1], encoding='utf-8')):
    build(s)
