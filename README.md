# Petit Nid

Prototype d'une plateforme de garde d'enfants dans l'Oise (nom provisoire).

- Une seule page : `public/index.html`, sans étape de build.
- Hors de claude.ai, les données (profils, demandes) sont gardées dans le navigateur de chaque testeur (localStorage). Chaque personne voit donc ses propres données.
- Hébergement : Cloudflare Workers (assets statiques), config dans `wrangler.jsonc`, déploiement avec `npx wrangler deploy`.
