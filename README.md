# Petit Nid

Prototype d'une plateforme de garde d'enfants dans l'Oise (nom provisoire).

- Une seule page : `public/index.html`, sans étape de build.
- Hors de claude.ai, les données (profils, demandes) sont gardées dans le navigateur de chaque testeur (localStorage). Chaque personne voit donc ses propres données.
- Hébergement : Cloudflare Workers (assets statiques), config dans `wrangler.jsonc`, déploiement avec `npx wrangler deploy`.

## Données officielles

Les chiffres de secteur et de tarifs (page Tarifs, encadré « Votre secteur ») viennent des données ouvertes de la CAF (data.caf.fr, places au 31/12/2024), de l'Urssaf-Pajemploi (open.urssaf.fr, 2018-2025) et de geo.api.gouv.fr (communes). Licence Ouverte 2.0.

## Crèches et MAM réelles

`public/structures.json` liste des structures réelles de l'Oise, chargées par la page à part des profils de nounous (fictifs pour l'instant). Elles s'affichent sur la carte (pastilles « C » et « M »), dans une liste « Données officielles » et dans le filtre Type. Chaque fiche cite sa source.

- MAM : répertoire national des associations (RNA), associations actives de l'Oise dont l'objet est une maison d'assistants maternels. Position : centre de la commune, sauf adresse publiée.
- Crèches : base Sirene de l'Insee via l'API Recherche d'entreprises (recherche-entreprises.api.gouv.fr), établissements actifs et diffusibles de l'Oise, activité 88.91A « accueil de jeunes enfants ». Sont écartés : relais, centres sociaux, entreprises de garde à domicile, entrepreneurs individuels sans enseigne et adresses de domiciliation chez un particulier.
- Limite : les crèches gérées directement par une mairie n'ont souvent pas de SIRET propre en 88.91A et peuvent manquer.
- Mise à jour : `python3 data/construire_structures.py public/structures.json` (après avoir récupéré les données, voir le script).
- Licence Ouverte 2.0. Aucune donnée de particulier : seulement des structures.

## Fichiers du site

- `public/fonts/` : police Figtree (licence SIL OFL, voir `OFL.txt`), hébergée sur le site pour ne rien charger depuis Google.
- `public/og.png`, `public/apple-touch-icon.png` : images générées en code avec Remotion, source dans `design/images/`.
- `public/robots.txt`, `public/sitemap.xml`, `public/404.html` : toute adresse inconnue renvoie une vraie page 404 (`not_found_handling: "404-page"`).

## Pages légales

`public/mentions-legales.html`, `public/confidentialite.html`, `public/cgu.html`, `public/cookies.html` (style commun `public/legal.css`), liées depuis le pied de page. Les champs à remplir une fois la société créée sont surlignés en jaune et marqués `[À COMPLÉTER`. Pour les retrouver : `grep -n "À COMPLÉTER\|À RETIRER" public/*.html`.
