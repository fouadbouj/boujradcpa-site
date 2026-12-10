import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
exec(open(HERE / 'data.py', encoding='utf-8').read())

EXTRA = {
 'fr': dict(rot=['Des chiffres clairs.', 'Des impôts maîtrisés.', 'Une croissance accompagnée.'], pre='Avec nous,',
   vT='Notre façon de travailler',
   vals=[('Clarté', 'Des états financiers et des explications que vous comprenez, sans jargon.'),
         ('Rigueur', "Chaque dossier est révisé et concilié avant d'être remis."),
         ('Proximité', 'Un interlocuteur qui connaît votre dossier et répond rapidement.'),
         ('Efficacité', 'Des outils numériques sécurisés pour moins de papier et plus de temps pour vous.')],
   mq=['Tenue de livres', 'États financiers', 'Impôts des sociétés', 'Impôts des particuliers', 'TPS / TVQ', 'Paie', "Démarrage d'entreprise", 'Planification fiscale'],
   talk='Parlons de vos projets', scroll='Défiler'),
 'en': dict(rot=['Clear numbers.', 'Taxes under control.', 'Growth with support.'], pre='With us,',
   vT='How we work',
   vals=[('Clarity', 'Financial statements and explanations you understand, without jargon.'),
         ('Rigour', 'Every file is reviewed and reconciled before it is delivered.'),
         ('Close at hand', 'One contact who knows your file and replies quickly.'),
         ('Efficiency', 'Secure digital tools for less paper and more time for you.')],
   mq=['Bookkeeping', 'Financial statements', 'Corporate tax', 'Personal tax', 'GST / QST', 'Payroll', 'Starting a business', 'Tax planning'],
   talk="Let's talk about your projects", scroll='Scroll')}

CSS = open(HERE / 'site2.css', encoding='utf-8').read()
JS = open(HERE / 'site2.js', encoding='utf-8').read()
ARROW = '→'

def header(L, pre=''):
    d = T[L]
    ids = ['services', 'approche' if L == 'fr' else 'approach', 'clientele' if L == 'fr' else 'clients', 'contact']
    nav = ''.join(f'<a href="{pre}#{i}">{n}</a>' for i, n in zip(ids[:3], d['nav'][:3])) + ('<a href="/guides/">Chroniques</a>' if L == 'fr' else '<a href="/guides/" hreflang="fr">Insights (FR)</a>') + f'<a href="{pre}#{ids[3]}">{d["nav"][3]}</a>'
    return f'''<header><div class="wrap nav"><a class="brand" href="{d['home']}">{wordmark()}</a><nav class="links" aria-label="Navigation">{nav}</nav>
<a class="lang" href="{d['other']}" hreflang="{'en' if L == 'fr' else 'fr'}" title="{d['otherfull']}">{d['otherlbl']}</a><button class="btn mint cxb" id="cxB" aria-expanded="false" aria-controls="cxP">{d['login']}<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8"/></svg></button></div>
<div class="cxp" id="cxP" role="region" aria-label="{d['login']}"><div class="wrap cxg">
<div class="cxc cxm"><p class="cxk">{d['cx_it']}</p><p class="cxd">{d['cx_id']}</p><a class="btn deep" href="{APP}/intranet.html">{d['cx_ib']}</a><p class="cxn">{d['cx_in']}</p></div>
<div class="cxc cxm"><p class="cxk">{d['cx_pt']}</p><p class="cxd">{d['cx_pd']}</p><a class="btn deep" href="{APP}/portail.html">{d['cx_pb']}</a><p class="cxn">{d['cx_pn']}</p></div>
</div></div></header>'''

def page(L):
    d = T[L]; x = EXTRA[L]
    ids = ['services', 'approche' if L == 'fr' else 'approach', 'clientele' if L == 'fr' else 'clients', 'contact']
    nav = ''.join(f'<a href="#{i}">{n}</a>' for i, n in zip(ids, d['nav'])) + ('<a href="/guides/">Chroniques</a>' if L == 'fr' else '<a href="/guides/" hreflang="fr">Insights (FR)</a>')
    heights = [22, 30, 26, 38, 34, 46, 42, 55, 50, 62, 58, 70, 66, 80, 76, 92]
    cols = ''.join(f'<i class="{"hi" if j == len(heights) - 1 else ""}" style="height:{h}%;animation-delay:{j*70}ms"></i>' for j, h in enumerate(heights))
    mq = ''.join(f'<span>{m}</span>' for m in x['mq'] * 2)
    rows = ''.join(f'<article class="row rv" data-d="{(i%4)*60}"><svg viewBox="0 0 32 32" aria-hidden="true">{ICON[k]}</svg><h3>{t}</h3><p>{p}</p><span class="go" aria-hidden="true">{ARROW}</span></article>' for i, (k, t, p) in enumerate(d['sv']))
    vals = ''.join(f'<div class="rv" data-d="{i*90}"><span class="dot"></span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(x['vals']))
    steps = ''.join(f'<li class="rv" data-d="{i*150}"><b>{i+1}</b><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(d['steps']))
    cl = ''.join(f'<li class="rv" data-d="{i*60}">{c}</li>' for i, c in enumerate(d['cl']))
    hr = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in d['hr'])
    f = d['f']
    opts = ''.join(f'<option>{t}</option>' for _, t, _ in d['sv']) + f'<option>{f["other"]}</option>'
    thanks_url = '/merci.html' if L == 'fr' else '/en/merci.html'
    words = json.dumps(x['rot'], ensure_ascii=False).replace("'", '&#39;')
    return f'''<!DOCTYPE html>
<html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d['title']}</title><meta name="description" content="{d['desc']}"><script>document.documentElement.classList.add('js')</script>
<link rel="canonical" href="https://boujradcpa.com{'/' if L=='fr' else '/en/'}"><link rel="alternate" hreflang="fr-CA" href="https://boujradcpa.com/"><link rel="alternate" hreflang="en-CA" href="https://boujradcpa.com/en/"><link rel="alternate" hreflang="x-default" href="https://boujradcpa.com/">
<meta property="og:type" content="website"><meta property="og:url" content="https://boujradcpa.com{'/' if L=='fr' else '/en/'}"><meta property="og:locale" content="{'fr_CA' if L=='fr' else 'en_CA'}"><meta property="og:site_name" content="Boujrad CPA Inc.">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"AccountingService","name":"Boujrad CPA Inc.","url":"https://boujradcpa.com/","description":{json.dumps(d['desc'],ensure_ascii=False)},"areaServed":[{{"@type":"City","name":"Laval"}},{{"@type":"State","name":"Québec"}}],"address":{{"@type":"PostalAddress","addressLocality":"Laval","addressRegion":"QC","addressCountry":"CA"}},"knowsLanguage":["fr","en"],"logo":"https://boujradcpa.com/icon-512.png"}}</script>
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta property="og:title" content="{d['title']}"><meta property="og:description" content="{d['desc']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
{header(L)}
<main>
<section class="hero"><div class="cols" aria-hidden="true">{cols}</div><div class="veil"></div>
<div class="wrap in"><p class="pre">{x['pre']}</p><h1><span data-w='{words}'>{x['rot'][0]}</span></h1><p>{d['lead']}</p>
<div class="acts"><a class="btn mint" href="#contact">{d['cta1']} <span class="ar">{ARROW}</span></a><a class="btn" href="#services">{d['cta2']}</a></div></div>
<div class="cue" aria-hidden="true"><b></b>{x['scroll']}</div></section>
<div class="mq" aria-hidden="true"><div>{mq}</div></div>
<section class="band" id="services"><div class="wrap"><div class="head rv"><h2>{d['svT']}</h2><p>{d['svL']}</p></div><div class="rows">{rows}</div>
<div class="card rv" style="margin-top:28px;display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center;justify-content:space-between"><div style="max-width:620px"><h3 style="margin:0 0 6px">{'Commandez en ligne' if L=='fr' else 'Order online'}</h3><p style="margin:0">{'Inscription à la TPS et à la TVQ, Registraire des entreprises, relevé d’emploi, déclaration d’une année passée… Prix affiché d’avance, documents déposés dans votre portail sécurisé, carte débitée seulement à la livraison.' if L=='fr' else 'GST/QST registration, Quebec enterprise register filings, records of employment, past-year returns… Price shown upfront, documents uploaded to your secure portal, card charged only on delivery (page in French).'}</p></div><a class="btn mint" href="{APP}/services.html">{'Voir les services en ligne' if L=='fr' else 'See online services'} <span class="ar">{ARROW}</span></a></div></div></section>
<section class="band" style="padding-top:0"><div class="wrap"><div class="head rv"><h2>{x['vT']}</h2><p>{' · '.join(a for a, _ in d['facts'])}</p></div><div class="vals">{vals}</div></div></section>
<section class="band soft" id="{ids[1]}"><div class="wrap"><div class="head rv"><h2>{d['apT']}</h2><p>{d['apL']}</p></div><ol class="steps">{steps}</ol></div></section>
<section class="band" id="{ids[2]}"><div class="wrap"><div class="head rv"><h2>{d['clT']}</h2><p>{d['facts'][2][1]}</p></div><ul class="cl">{cl}</ul></div></section>
<section class="band contact" id="contact"><div class="wrap ct">
<div class="rv"><h2>{x['talk']}</h2><p class="lead">{d['ctL']}</p>
<div class="card"><h3>{d['adrT']}</h3><address>{'<br>'.join(d['adr'])}</address><p style="margin:12px 0 0"><a class="maplink" href="{MAPS}" rel="noopener" target="_blank">{d['map']} {ARROW}</a></p></div>
<div class="card"><h3>{d['hrT']}</h3><table class="hours">{hr}</table></div>
<div class="card"><h3>{'Prendre rendez-vous' if L=='fr' else 'Book a meeting'}</h3><p style="margin:0 0 12px">{'Choisissez vous-même le moment : à notre bureau, par téléphone ou en vidéoconférence.' if L=='fr' else 'Pick a time yourself: at our office, by phone or by video call (meetings in French or English).'}</p><a class="btn mint" href="{APP}/rdv.html">{'Voir les disponibilités' if L=='fr' else 'See available times'} <span class="ar">{ARROW}</span></a></div></div>
<form class="rv" data-d="120" name="contact" method="POST" action="{thanks_url}" data-netlify="true" netlify-honeypot="bot-field">
<h3 class="full">{d['ctT']}</h3>
<input type="hidden" name="form-name" value="contact"><input type="hidden" name="langue" value="{L}">
<p class="hp"><label>Ne pas remplir <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
<label>{f['name']}<input id="c-nom" name="nom" required autocomplete="name"></label>
<label>{f['company']}<input id="c-ent" name="entreprise" autocomplete="organization"></label>
<label>{f['email']}<input id="c-mail" name="courriel" type="email" required autocomplete="email"></label>
<label>{f['phone']}<input id="c-tel" name="telephone" type="tel" autocomplete="tel"></label>
<label class="full">{f['svc']}<select id="c-svc" name="service">{opts}</select></label>
<label class="full">{f['msg']}<textarea id="c-msg" name="message" required></textarea></label>
<p class="note full">{f['note']}</p><div class="full"><button class="btn deep" type="submit">{f['send']} <span class="ar">{ARROW}</span></button></div></form>
</div></section></main>
<footer><div class="wrap"><div><a class="brand" href="{d['home']}">{wordmark(24)}</a><p style="margin:12px 0 0">{', '.join(d['adr'][:2])}</p></div>
<div><p style="margin:0;color:#fff">{d['hrT']}</p><p style="margin:4px 0 0">{d['hr'][0][0]} : {d['hr'][0][1]} · {d['hr'][1][0]} : {d['hr'][1][1]}</p></div>
<div><p style="margin:0"><a href="/guides/">Chroniques et guides</a> · <a href="{APP}/services.html">{'Services en ligne' if L=='fr' else 'Online services (FR)'}</a> · <a href="{APP}/documents-impots.html">{'Documents à fournir pour vos impôts' if L=='fr' else 'Tax documents checklist'}</a> · <a href="{APP}/portail.html">{d['cx_pt']}</a> · <a href="{APP}/intranet.html">{d['members']}</a> · <a href="{d['other']}">{d['otherfull']}</a></p><p style="margin:4px 0 0">© 2026 Boujrad CPA Inc. {d['foot']}</p></div></div></footer>
<script>{JS}</script></body></html>'''

def thanks(L):
    d = T[L]
    return f'''<!DOCTYPE html><html lang="{d['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{d['thanksT']}</title><meta name="robots" content="noindex"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>
<header class="solid"><div class="wrap nav"><a class="brand" href="{d['home']}">{wordmark()}</a><a class="btn deep" href="{APP}/intranet.html">{d['members']}</a></div></header>
<main class="thanks"><div class="wrap"><h1>{d['thanksT']}</h1><p style="color:#cdd6e3">{d['thanksL']}</p><p><a class="btn mint" href="{d['home']}">{d['back']}</a></p></div></main></body></html>'''

for p in OUT.glob('**/*'):
    if p.is_file() and 'courriel' not in p.parts: p.unlink()  # site/courriel/ (logo des courriels) n'est pas produit par le build
(OUT / 'en').mkdir(parents=True, exist_ok=True)
(OUT / 'index.html').write_text(page('fr'), encoding='utf-8')
(OUT / 'en' / 'index.html').write_text(page('en'), encoding='utf-8')
(OUT / 'merci.html').write_text(thanks('fr'), encoding='utf-8')
(OUT / 'en' / 'merci.html').write_text(thanks('en'), encoding='utf-8')
(OUT / 'favicon.svg').write_text(logo(64).replace('width="64" height="64" ', '').replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding='utf-8')
# Icônes en PNG et .ico pour Google (résultats de recherche), les navigateurs et l'écran d'accueil des téléphones
import shutil, subprocess
if shutil.which('rsvg-convert'):
    from PIL import Image
    for n in (48, 96, 180, 192, 512):
        subprocess.run(['rsvg-convert', '-w', str(n), '-h', str(n), '-o', str(OUT / f'icon-{n}.png'), str(OUT / 'favicon.svg')], check=True)
    (OUT / 'apple-touch-icon.png').write_bytes((OUT / 'icon-180.png').read_bytes()); (OUT / 'icon-180.png').unlink()
    Image.open(OUT / 'icon-96.png').save(OUT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
(OUT / '_redirects').write_text('/intranet  ' + APP + '  302\n/espace-membres  ' + APP + '  302\n/members  ' + APP + '  302\n/portail  ' + APP + '/portail.html  302\n/portal  ' + APP + '/portail.html  302\n/centre  ' + APP + '/centre.html  302\n', encoding='utf-8')
exec(open(HERE / 'guides.py', encoding='utf-8').read())
guides(OUT, CSS, wordmark, APP)
print('ok')

# Plan du site et robots pour les moteurs de recherche
_pages=sorted(str(p.relative_to(OUT)).replace('\\','/') for p in OUT.glob('**/*.html') if 'merci' not in p.name)
_urls=['https://boujradcpa.com/'+('' if x=='index.html' else x.replace('index.html','')) for x in _pages]
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in _urls)+'</urlset>\n', encoding='utf-8')
(OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /merci.html\nDisallow: /en/merci.html\nSitemap: https://boujradcpa.com/sitemap.xml\n', encoding='utf-8')
