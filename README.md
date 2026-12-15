# Petit Nid

Prototype d'une plateforme de garde d'enfants dans l'Oise (nom provisoire).

- Une seule page : `public/index.html`, sans étape de build.
- Hors de claude.ai, les données (profils, demandes) sont gardées dans le navigateur de chaque testeur (localStorage). Chaque personne voit donc ses propres données.
- Hébergement : Cloudflare Workers (assets statiques), config dans `wrangler.jsonc`, déploiement avec `npx wrangler deploy`.

## Données officielles

Les chiffres de secteur et de tarifs (page Tarifs, encadré « Votre secteur ») viennent des données ouvertes de la CAF (data.caf.fr, places au 31/12/2024), de l'Urssaf-Pajemploi (open.urssaf.fr, 2018-2025) et de geo.api.gouv.fr (communes). Licence Ouverte 2.0.

## Fichiers du site

- `public/fonts/` : police Figtree (licence SIL OFL, voir `OFL.txt`), hébergée sur le site pour ne rien charger depuis Google.
- `public/og.png`, `public/apple-touch-icon.png` : images générées en code avec Remotion, source dans `design/images/`.
- `public/robots.txt`, `public/sitemap.xml`, `public/404.html` : toute adresse inconnue renvoie une vraie page 404 (`not_found_handling: "404-page"`).
