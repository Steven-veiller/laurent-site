#!/usr/bin/env python3
"""Construit le blog de laurent-garrigues.fr à partir des articles en Markdown.

Usage : python3 outils/blog.py
  - lit blog/articles/*.md (un fichier par article, avec un en-tête)
  - lit blog/existants.json (les 3 premiers articles écrits à la main)
  - écrit article-<slug>.html pour chaque article Markdown
  - met à jour la liste de blog.html, les 3 derniers articles de index.html,
    le bloc « Prochain article » (depuis blog/calendrier.json) et sitemap.xml

En-tête d'un article (entre deux lignes ---) :
  titre, slug, date (AAAA-MM-JJ), categorie, description, chapo,
  image (nom du fichier dans img/), legende, minutes, cta_titre, cta_texte
Blocs spéciaux dans le texte :
  ::: liste        (liste à coches dans un encadré, une ligne « - » par point)
  ::: encadre Titre (encadré avec un titre, texte libre)
  ::: devis        (bandeau « Demander un devis »)
  ::: photos       (grille de photos : une ligne ![légende](fichier.jpg) par photo)
  ::: avant-apres  (paires de photos marquées Avant / Après, dans cet ordre)
Vidéo : ![légende](fichier.mp4), muette et en boucle, avec fichier.jpg comme image d'attente
  :::              (fin d'un bloc liste, encadre ou photos)
Photo seule dans le texte : ![légende](fichier.jpg), fichier dans img/
"""
import datetime as dt, html, json, pathlib, re, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://www.laurent-garrigues.fr'
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
TEL_SVG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
OBLIG = ['titre', 'slug', 'date', 'categorie', 'description', 'chapo', 'image', 'legende']


def date_fr(d):
    d = dt.date.fromisoformat(d)
    return f'{d.day}{"er" if d.day == 1 else ""} {MOIS[d.month - 1]} {d.year}'


def esc(s):
    s = html.escape(str(s), quote=True)
    return re.sub(r' ([?!:;»])', '\u00a0\\1', s).replace('« ', '«\u00a0')


EN_LIGNE = set()  # fichiers article-*.html déjà publiés


def lien(m):
    texte, url = m.group(1), m.group(2)
    # Lien vers un article pas encore publié : on garde le texte, sans lien (il apparaîtra le jour venu).
    if re.match(r'^article-[\w-]+\.html', url) and url.split('#')[0] not in EN_LIGNE:
        return texte
    ext = ' target="_blank" rel="noopener"' if url.startswith('http') else ''
    return f'<a href="{url}"{ext}>{texte}</a>'


def inline(s):
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<i>\1</i>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lien, s)
    return s


def cta(titre, texte):
    return (f'<div class="inline-cta"><div><b>{esc(titre)}</b><span>{esc(texte)}</span></div><div class="bt">'
            f'<a class="btn sun" href="./#devis">Demander un devis gratuit</a>'
            f'<a class="btn out-l" href="tel:+33684211704">{TEL_SVG}Appeler Laurent</a></div></div>')


def markdown(texte, meta):
    out, para, liste, bloc = [], [], None, None
    ordre = False

    def fin_para():
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>')
            para.clear()

    def fin_liste():
        nonlocal liste
        if liste is not None:
            cls = ' class="checks"' if bloc == 'liste' and not ordre else ''
            tag = 'ol' if ordre else 'ul'
            out.append(f'<{tag}{cls}>' + ''.join(f'<li>{inline(x)}</li>' for x in liste) + f'</{tag}>')
            liste = None

    for ligne in texte.splitlines():
        l = ligne.rstrip()
        if l.startswith(':::'):
            fin_para(); fin_liste()
            arg = l[3:].strip()
            if arg == '':
                if bloc:
                    out.append('</div>')
                bloc = None
            elif arg == 'devis':
                out.append(cta(meta.get('cta_titre', 'Parlons de votre jardin'), meta.get('cta_texte', 'Visite gratuite de Narbonne à Mèze. Devis par mail sous 24 h.')))
            elif arg == 'photos':
                bloc = 'photos'; out.append('<div class="photos">')
            elif arg == 'avant-apres':
                bloc = 'photos'; out.append('<div class="photos aa">')
            elif arg == 'liste':
                bloc = 'liste'; out.append('<div class="box">')
            elif arg.startswith('encadre'):
                bloc = 'encadre'; t = arg[len('encadre'):].strip()
                out.append('<div class="box">' + (f'<b class="t">{inline(t)}</b>' if t else ''))
            continue
        if not l.strip():
            fin_para(); fin_liste(); continue
        m = re.match(r'^!\[([^\]]*)\]\(([^)\s]+)\)$', l.strip())
        if m:
            fin_para(); fin_liste()
            f = m.group(2).removeprefix('img/')
            if not (RACINE / 'img' / f).exists():
                sys.exit(f'image introuvable img/{f}')
            leg = inline(m.group(1))
            if f.endswith('.mp4'):
                poster = f[:-4] + '.jpg'
                media = (f'<video src="img/{esc(f)}" poster="img/{esc(poster)}" autoplay muted loop playsinline preload="metadata" '
                         f'aria-label="{esc(m.group(1))}"></video>')
            else:
                media = f'<img src="img/{esc(f)}" alt="{esc(m.group(1))}" loading="lazy">'
            out.append(f'<figure>{media}' + (f'<figcaption>{leg}</figcaption>' if leg else '') + '</figure>')
            continue
        m = re.match(r'^(#{2,3})\s+(.*)', l)
        if m:
            fin_para(); fin_liste()
            n = len(m.group(1)); out.append(f'<h{n}>{inline(m.group(2))}</h{n}>'); continue
        m = re.match(r'^\s*(?:([-*])|\d+[.)])\s+(.*)', l)
        if m:
            fin_para()
            num = m.group(1) is None
            if liste is not None and num != ordre:
                fin_liste()
            if liste is None:
                liste, ordre = [], num
            liste.append(m.group(2)); continue
        fin_liste(); para.append(l.strip())
    fin_para(); fin_liste()
    if bloc:
        out.append('</div>')
    return '\n'.join(out)


def lire_article(p):
    brut = p.read_text(encoding='utf-8')
    m = re.match(r'^---\n(.*?)\n---\n(.*)$', brut, re.S)
    if not m:
        sys.exit(f'{p.name} : en-tête --- manquant')
    meta = {}
    for l in m.group(1).splitlines():
        if ':' in l:
            k, v = l.split(':', 1); meta[k.strip()] = v.strip()
    manque = [k for k in OBLIG if not meta.get(k)]
    if manque:
        sys.exit(f'{p.name} : il manque {", ".join(manque)}')
    if not (RACINE / 'img' / meta['image']).exists():
        sys.exit(f'{p.name} : image introuvable img/{meta["image"]}')
    dt.date.fromisoformat(meta['date'])
    meta['corps'] = m.group(2)
    mots = len(re.sub(r'[#*:\[\]()\-]', ' ', meta['corps']).split())
    meta['minutes'] = max(2, round(mots / 200))  # temps de lecture calculé
    meta['fichier'] = f'article-{meta["slug"]}.html'
    return meta


def carte(a, premier=False):
    return (f'<a class="post{" first" if premier else ""}" href="{a["fichier"]}"><div class="im"><img src="img/{a["image"]}" alt="" loading="lazy"></div>'
            f'<div class="bd"><span class="tag">{esc(a["categorie"])}</span><h2>{esc(a["titre"])}</h2><p>{esc(a["description"])}</p>'
            f'<span class="meta">{date_fr(a["date"])} · {a["minutes"]} min de lecture</span><span class="more">Lire l\'article →</span></div></a>')


def carte_accueil(a):
    return (f'<a class="bp" href="{a["fichier"]}"><div class="im"><img class="ph" src="img/{a["image"]}" alt="" loading="lazy"></div>'
            f'<div class="bd"><span class="tag">{esc(a["categorie"])}</span><h3>{esc(a["titre"])}</h3><span class="meta">{date_fr(a["date"])} · {a["minutes"]} min</span></div></a>')


def remplacer(texte, nom, contenu):
    motif = re.compile(rf'(<!-- {nom} -->).*?(<!-- /{nom} -->)', re.S)
    if not motif.search(texte):
        sys.exit(f'Repère <!-- {nom} --> introuvable')
    return motif.sub(lambda m: m.group(1) + contenu + m.group(2), texte)


def page_article(a, autres, gabarit):
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a['titre'], "datePublished": a['date'],
          "author": {"@type": "Person", "name": "Laurent Garrigues"}, "image": f'{SITE}/img/{a["image"]}', "description": a['description'],
          "mainEntityOfPage": f'{SITE}/{a["fichier"]}',
          "publisher": {"@type": "LocalBusiness", "name": "Laurent Garrigues, paysagiste", "telephone": "+33684211704",
                        "address": {"@type": "PostalAddress", "addressLocality": "Béziers", "postalCode": "34500", "addressCountry": "FR"}}}
    corps = markdown(a['corps'], a)
    if 'inline-cta' not in corps.split('</h2>')[-1]:
        corps += '\n' + cta('Parlons de votre jardin', 'Visite gratuite de Narbonne à Mèze. Devis par mail sous 24 h.')
    t = gabarit
    t = t.replace('{{TITRE_PAGE}}', esc(a.get('titre_seo') or a['titre']) + ' · Laurent Garrigues')
    t = t.replace('{{DESCRIPTION}}', esc(a['description']))
    t = t.replace('{{CANONIQUE}}', f'{SITE}/{a["fichier"]}')
    t = t.replace('{{IMAGE_ABS}}', f'{SITE}/img/{a["image"]}')
    t = t.replace('{{JSONLD}}', json.dumps(ld, ensure_ascii=False))
    t = t.replace('{{CATEGORIE}}', esc(a['categorie']))
    t = t.replace('{{TITRE}}', esc(a['titre']))
    t = t.replace('{{CHAPO}}', inline(a['chapo']))
    t = t.replace('{{DATE}}', date_fr(a['date']))
    t = t.replace('{{MINUTES}}', str(a['minutes']))
    t = t.replace('{{IMAGE}}', esc(a['image']))
    t = t.replace('{{LEGENDE}}', esc(a['legende']))
    t = t.replace('{{CORPS}}', corps)
    t = t.replace('{{AUSSI}}', ''.join(carte(x) for x in autres))
    return t


def main():
    auj = dt.date.today().isoformat()
    gabarit = (RACINE / 'blog' / 'gabarit-article.html').read_text(encoding='utf-8')
    articles = [lire_article(p) for p in sorted((RACINE / 'blog' / 'articles').glob('*.md'))]
    slugs = [a['slug'] for a in articles]
    if len(slugs) != len(set(slugs)):
        sys.exit('Deux articles ont le même slug')
    publies = [a for a in articles if a['date'] <= auj]
    anciens = json.loads((RACINE / 'blog' / 'existants.json').read_text(encoding='utf-8'))
    tous = sorted(publies + anciens, key=lambda a: a['date'], reverse=True)
    EN_LIGNE.update(a['fichier'] for a in tous)
    for a in articles:  # retire une page publiée par erreur avant sa date
        if a['date'] > auj and (RACINE / a['fichier']).exists():
            (RACINE / a['fichier']).unlink()

    for a in publies:
        meme = [x for x in tous if x is not a and x['categorie'] == a['categorie']]
        autres, vues = [], {a.get('image')}
        for x in meme + [x for x in tous if x is not a and x not in meme]:
            if len(autres) < 3 and x.get('image') not in vues:  # jamais deux fois la même photo
                autres.append(x); vues.add(x.get('image'))
        (RACINE / a['fichier']).write_text(page_article(a, autres, gabarit), encoding='utf-8')

    cal = json.loads((RACINE / 'blog' / 'calendrier.json').read_text(encoding='utf-8'))
    faits = {a['slug'] for a in articles}
    a_venir = sorted((a for a in articles if a['date'] > auj), key=lambda a: a['date'])
    if a_venir:
        prochain, jour = a_venir[0], a_venir[0]['date']
    else:
        prochain = next((s for s in cal['sujets'] if s['slug'] not in faits), None)
        jour = next_date(auj, cal) if prochain else None
    if prochain:
        bloc = (f'<div class="soon"><div><b>Prochain article le {date_fr(jour)}</b><br><span>{esc(prochain["titre"])}</span></div>'
                f'<a class="btn pri" href="./#devis">Demander un devis gratuit</a></div>')
    else:
        bloc = ''

    blog = (RACINE / 'blog.html').read_text(encoding='utf-8')
    blog = remplacer(blog, 'BLOG:LISTE', '<div class="posts">' + ''.join(carte(a, i == 0) for i, a in enumerate(tous)) + '</div>')
    blog = remplacer(blog, 'BLOG:PROCHAIN', bloc)
    (RACINE / 'blog.html').write_text(blog, encoding='utf-8')

    idx = (RACINE / 'index.html').read_text(encoding='utf-8')
    idx = remplacer(idx, 'BLOG:DERNIERS', '\n   ' + '\n   '.join(carte_accueil(a) for a in tous[:3]) + '\n   ')
    (RACINE / 'index.html').write_text(idx, encoding='utf-8')

    urls = [('', auj), ('blog.html', tous[0]['date'] if tous else auj)] + [(a['fichier'], a['date']) for a in tous]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += ''.join(f'  <url><loc>{SITE}/{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls)
    sm += '</urlset>\n'
    (RACINE / 'sitemap.xml').write_text(sm, encoding='utf-8')
    print(f'{len(tous)} articles en ligne, {len(a_venir)} programmés (dernier : {a_venir[-1]["date"] if a_venir else "aucun"}).'
          + (f' Prochain sujet : {prochain["titre"]}' if prochain else ' Calendrier terminé.'))


def next_date(auj, cal):
    """Prochain jour de publication d'après le rythme du calendrier."""
    d = dt.date.fromisoformat(auj) + dt.timedelta(days=1)
    bascule = dt.date.fromisoformat(cal['rythme_hebdo_a_partir_du'])
    while True:
        jours = cal['jours_rythme_2'] if d < bascule else cal['jours_rythme_1']
        if d.isoweekday() in jours:
            return d.isoformat()
        d += dt.timedelta(days=1)


if __name__ == '__main__':
    main()
