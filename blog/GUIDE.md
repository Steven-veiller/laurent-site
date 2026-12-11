# Guide d'écriture du blog de Laurent Garrigues

Ce guide sert à écrire chaque nouvel article, à la main ou par la tâche programmée.

## Le rythme

- Jusqu'au 13 juin 2027 : 2 articles par semaine, le lundi et le jeudi.
- À partir du 14 juin 2027 : 1 article par semaine, le lundi.
- Les articles sont écrits à l'avance, chacun avec sa date de publication dans son nom de fichier et son en-tête. Chaque matin, l'automatisation GitHub `.github/workflows/blog.yml` lance `outils/blog.py` : les articles dont la date est arrivée apparaissent sur le site, les autres restent cachés.
- Un lien vers un article pas encore publié s'affiche en texte simple, puis devient un vrai lien le jour où l'article sort.
- Les sujets sont dans `blog/calendrier.json`, dans l'ordre. On prend le premier sujet qui n'a pas encore de fichier dans `blog/articles/`.
- Quand il reste moins de 6 sujets, on en ajoute 10 à la fin du calendrier, en suivant les priorités ci-dessous.

## Les deux mots-clés principaux : « jardinier Béziers » et « paysagiste Béziers »

Chaque article doit renforcer ces deux recherches, en plus de son sujet :

- « jardinier à Béziers » et « paysagiste à Béziers » (ou « jardinier paysagiste à Béziers ») apparaissent chacun au moins une fois dans le texte, naturellement.
- Dans le premier paragraphe, Laurent se présente comme « jardinier paysagiste à Béziers ».
- Les articles sur une autre commune disent « à [commune], à X km de Béziers » ou « près de Béziers ».
- Un lien interne avec un texte comme « jardinier à Béziers » ou « paysagiste à Béziers » vers l'accueil (`./`) ou vers un article du blog.
- Quand c'est naturel, Béziers est dans le titre.

## La priorité : le local

Le but du blog est que Laurent sorte sur Google (et dans les réponses des IA) quand quelqu'un cherche un jardinier près de chez lui. Donc :

- Une commune ou un quartier de la zone dans le titre, dans le premier paragraphe et dans au moins un intertitre.
- La zone de Laurent : de Narbonne à Mèze, autour de Béziers. Communes : Béziers, Sérignan, Valras-Plage, Vendres, Sauvian, Villeneuve-lès-Béziers, Cers, Portiragnes, Vias, Agde, Marseillan, Mèze, Pézenas, Servian, Bassan, Espondeilhan, Magalas, Puissalicon, Lignan-sur-Orb, Corneilhan, Thézan-lès-Béziers, Maraussan, Cazouls-lès-Béziers, Maureilhan, Colombiers, Nissan-lez-Ensérune, Lespignan, Capestang, Montady, Poilhes, Puisserguier, Murviel-lès-Béziers, Boujan-sur-Libron, Bessan, Florensac, Saint-Thibéry, Montblanc, Valros, Alignan-du-Vent, Abeilhan, Narbonne, Coursan, Fleury d'Aude.
- Des détails vrais du coin : la tramontane, le marin, les étés secs, les sols calcaires ou sableux, le bord de mer et le sel, l'étang de Thau, le canal du Midi, l'Orb, les vignes, les résidences secondaires et les locations de vacances.
- Les articles « Jardinier à [commune] » : présenter ce que Laurent fait sur place (prestations ci-dessous), les jardins typiques de la commune (maisons de village, lotissements, villas, bord de mer…), les problèmes du coin et comment il les règle, puis le devis. Jamais inventer de client, de chantier ou d'avis précis.

## La voix

- Laurent parle à la première personne (« je »), simplement, comme à un voisin. Pas de jargon.
- Phrases courtes. Vouvoyer le lecteur.
- Utile avant tout : le lecteur doit apprendre quelque chose de concret (quand, comment, combien de temps, quelles erreurs éviter).

## Ce que fait Laurent (ne rien promettre d'autre)

- Entretien du jardin : tonte et entretien du gazon, désherbage, ramassage de feuilles, potager, entretien régulier ou ponctuel.
- Débroussaillage, y compris le débroussaillement obligatoire.
- Aménagement sur mesure : massifs, jardin sec, goutte-à-goutte, plantations.
- Taille des petits arbres et petit élagage : oliviers (sa spécialité, mise en forme), mûriers en tête de chat, fruitiers, palmiers (nettoyage, traitement des maladies).
- Haies et arbustes : taille, cyprès, lauriers, broyage ou évacuation des déchets verts.
- Nettoyage : terrasses, allées, gazon synthétique.
- Il ne fait PAS d'abattage ni de gros élagage d'arbres : ne jamais les proposer.

## Les faits à respecter

- Entreprise créée en 2011, à Béziers. Plus de 300 jardins suivis.
- Laurent est responsable de la coopérative de jardiniers Vert Occitan, agréée Services à la personne.
- Le crédit d'impôt (ou la réduction) de 50 % porte seulement sur l'entretien courant (tonte, haies, désherbage, ramassage de feuilles…). Pas sur les créations, ni l'élagage.
- Visite et devis gratuits, devis par mail sous 24 h. Téléphone : 06 84 21 17 04.
- Après chaque passage, un petit compte rendu avec photos avant et après.
- Ne jamais donner de prix précis, sauf en renvoyant vers l'article des prix (`article-prix-paysagiste-beziers.html`).
- Ne jamais inventer de chiffre, de statistique, de règle ou de date d'arrêté. Une règle (débroussaillement, restrictions d'eau, brûlage) se vérifie sur une source officielle (herault.gouv.fr, service-public.fr, mairie) et se cite avec un lien.
- Pas de nom de client, pas de faux témoignage, pas de faux avis.

## La forme

- 700 à 1 100 mots. `minutes` = nombre de mots ÷ 200, arrondi.
- Titre de 50 à 70 caractères, avec la commune ou « Béziers » quand c'est possible.
- `description` : 140 à 160 caractères, donne envie de cliquer.
- `chapo` : 1 à 2 phrases qui disent tout de suite au lecteur ce qu'il va trouver.
- 3 à 5 intertitres `##`, dont un sous forme de question (« Combien de temps… ? », « Quand… ? »).
- Un bloc `::: liste` avec les points clés, un bloc `::: devis` au milieu et un autre à la fin.
- Un lien vers un autre article du blog, et un lien vers `./#devis` dans le texte.
- Une petite FAQ en fin d'article (2 ou 3 questions en `###`) quand le sujet s'y prête.
- `image` : une photo de `img/` qui va avec le sujet (voir le calendrier). `legende` : une phrase simple qui décrit la photo, sans inventer de lieu.

## Le fichier

`blog/articles/AAAA-MM-JJ-slug.md` :

```
---
titre: Quand tailler un mûrier en tête de chat à Béziers ? Le bon calendrier
slug: taille-murier-tete-de-chat-beziers
date: 2026-12-11
categorie: Taille et élagage
description: ...
chapo: ...
image: murier-apres.jpg
legende: ...
minutes: 5
cta_titre: Un mûrier à tailler cet hiver ?
cta_texte: Je passe voir l'arbre et je vous envoie un devis sous 24 h.
---

Texte en Markdown : ## intertitres, ### sous-titres, listes « - », **gras**, [liens](article-x.html).

::: liste
- point 1
- point 2
:::

::: devis
```

Puis : `python3 outils/blog.py`, vérifier qu'il n'y a pas d'erreur, et publier (commit + push sur `main`).
