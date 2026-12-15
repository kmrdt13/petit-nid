# Images du site (Remotion)

`index.tsx` produit `public/og.png` (image de partage 1200×630) et `public/apple-touch-icon.png` (180×180).

Pour les régénérer : dans un dossier avec `remotion`, `@remotion/cli`, `react` et `react-dom`, copier `index.tsx` dans `src/`, mettre `public/fonts/figtree-latin.woff2` dans `public/`, puis :

    npx remotion still src/index.tsx og out-og.png
    npx remotion still src/index.tsx icon out-icon.png
