# laurent-site

Site vitrine de Laurent Garrigues, jardinier paysagiste à Béziers.
Pages statiques (HTML, CSS, JS), hébergées avec GitHub Pages.

- `index.html` : page d'accueil
- `blog.html` et `article-*.html` : le blog
- `img/` : photos des chantiers
- Formulaire de devis : envoyé au relais Cloudflare `laurent-formulaire` (mails Brevo), avec anti-spam (champ piège, délai minimum, téléphone français, filtres de contenu, Turnstile en option via la constante `TS_KEY`)

## Le blog

- Les articles s'écrivent en Markdown dans `blog/articles/` (voir `blog/GUIDE.md`).
- Les sujets à venir sont dans `blog/calendrier.json`.
- `python3 outils/blog.py` fabrique les pages `article-*.html` et met à jour `blog.html`, l'accueil et `sitemap.xml`.
- Les articles sont écrits à l'avance et datés ; l'automatisation GitHub « Publication du blog » les met en ligne chaque matin à leur date.
- Rythme : 2 articles par semaine (lundi et jeudi) jusqu'au 13 juin 2027, puis 1 par semaine (lundi).
