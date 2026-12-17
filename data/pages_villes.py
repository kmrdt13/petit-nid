"""Génère les pages « Assistante maternelle à <ville> » (référencement local).

Données : uniquement ouvertes et officielles (CAF, Urssaf-Pajemploi, INSEE, Sirene, RNA), jamais les profils de démonstration.
Usage : python3 data/pages_villes.py  (depuis la racine du dépôt)
"""
import csv, json, math, re, unicodedata, html
from datetime import date

SITE = 'https://petit-nid.kevin-merandet.workers.dev'
TAUX = 4.21  # taux horaire net moyen Oise 2025 (Urssaf-Pajemploi)
VILLES = ['Venette', 'Compiègne', 'Margny-lès-Compiègne', 'Jaux', 'Clairoix', 'Choisy-au-Bac', 'Lacroix-Saint-Ouen', 'Le Meux', 'Jonquières',
          'Beauvais', 'Allonne', 'Goincourt', 'Creil', 'Nogent-sur-Oise', 'Montataire', 'Senlis', 'Chamant', 'Chantilly', 'Clermont', 'Noyon', 'Méru', 'Crépy-en-Valois']

def slug(s):
    s = unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def km(a, b, c, d):
    r = math.pi / 180
    x = (d - b) * r * math.cos((a + c) / 2 * r); y = (c - a) * r
    return 6371 * math.hypot(x, y)

e = html.escape
f1 = lambda v: f'{v:.1f}'.replace('.', ',')
eur = lambda v: f'{v:.2f}'.replace('.', ',') + ' €'
nb = lambda v: f'{int(v):,}'.replace(',', '\u202f')

C = {r['commune']: r for r in csv.DictReader(open('data/oise_communes_assmat.csv', encoding='utf-8'))}
S = json.load(open('public/structures.json', encoding='utf-8'))['s']
LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M4 22c4 9 28 9 32 0" fill="none" stroke="#c8553d" stroke-width="4" stroke-linecap="round"/><path d="M8 22c5-3 19-3 24 0" fill="none" stroke="#c8553d" stroke-opacity=".45" stroke-width="3" stroke-linecap="round"/><circle class="eg" cx="15" cy="17" r="5"/><circle class="eg" cx="25" cy="16" r="6"/></svg>'
TODAY = date.today().isoformat()

def head(title, desc, url, ld):
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="Petit Nid">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/villes.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="hd"><div class="wrap"><a class="logo" href="/" aria-label="Petit Nid, accueil">{LOGO}Petit Nid<span class="betab">Bêta</span></a>
<nav aria-label="Navigation"><a href="/assistante-maternelle/">Villes</a><a href="/#tarifs">Tarifs</a><a class="cta" href="/#trouver">Trouver une nounou</a></nav></div></header>
<main>'''

FOOT = '''</main>
<footer><div class="wrap"><div class="cols"><div><a class="logo" href="/">''' + LOGO + '''Petit Nid</a><p>Assistantes maternelles et gardes à domicile vérifiées dans l'Oise, avec le prix affiché. Version bêta.</p></div>
<div><h4>Parents</h4><ul><li><a href="/#trouver">Trouver une nounou</a></li><li><a href="/#tarifs">Tarifs par commune</a></li><li><a href="/assistante-maternelle/">Toutes les villes</a></li></ul></div>
<div><h4>Informations</h4><ul><li><a href="/mentions-legales">Mentions légales</a></li><li><a href="/confidentialite">Confidentialité</a></li><li><a href="/cgu">CGU</a></li><li><a href="/cookies">Cookies</a></li></ul></div></div>
<p class="src">Sources : CAF (data.caf.fr), Urssaf-Pajemploi (open.urssaf.fr), INSEE (geo.api.gouv.fr), base Sirene et Répertoire national des associations, sous Licence Ouverte 2.0.</p></div></footer>
</body>
</html>
'''

def page(v):
    c = C[v]; lat, lon = float(c['latitude']), float(c['longitude'])
    cp = c['codes_postaux'].split(';')[0]; pop = int(c['population']); epci = c['epci_nom']
    fam24 = int(c['familles_employant_assmat_2024'] or 0); fam21 = int(c['familles_employant_assmat_2021'] or 0)
    pl_i = int(float(c['places_assmat_interco_2024'] or 0)); cr_i = int(float(c['places_creche_interco_2024'] or 0))
    tx_i = float(c['taux_couverture_assmat_interco_2024'] or 0); txg_i = float(c['taux_couverture_global_interco_2024'] or 0)
    pl_c = c['places_assmat_commune_2024']; tx_c = c['taux_couverture_assmat_commune_2024']
    url = f'{SITE}/assistante-maternelle/{slug(v)}'
    st = sorted(((km(lat, lon, x['lat'], x['lon']), x) for x in S), key=lambda t: t[0])
    st = [t for t in st if t[0] <= 6][:10]
    vois = sorted(((km(lat, lon, float(o['latitude']), float(o['longitude'])), n) for n, o in C.items() if n != v and n in VILLES), key=lambda t: t[0])[:6]
    mois = round(TAUX * 40 * 52 / 12)
    evo = (f"en baisse par rapport à 2021 (environ {fam21})" if fam24 < fam21 else f"en hausse par rapport à 2021 (environ {fam21})" if fam24 > fam21 else "stable depuis 2021")
    faq = [
        (f"Combien coûte une assistante maternelle à {v} ?", f"Il n'existe pas de tarif officiel par commune. Dans l'Oise, le salaire net moyen d'une assistante maternelle est de {eur(TAUX)} par enfant et par heure (Urssaf-Pajemploi, 2025). Pour 40 heures par semaine, cela représente environ {mois} € nets par mois, auxquels s'ajoutent les indemnités d'entretien et, le cas échéant, de repas. Le complément de libre choix du mode de garde (CMG) de la CAF prend en charge une partie de ce coût."),
        (f"Est-il difficile de trouver une place à {v} ?", f"{v} fait partie de la {epci}, qui compte {nb(pl_i)} places chez les assistantes maternelles, soit {f1(tx_i)} places pour 100 enfants de moins de 3 ans (moyenne de l'Oise : 37,3). Il est conseillé de chercher plusieurs mois à l'avance, et d'élargir sa recherche aux communes voisines."),
        ("Comment vérifier qu'une assistante maternelle est agréée ?", "L'agrément est délivré par le service de protection maternelle et infantile (PMI) du Conseil départemental de l'Oise. Demandez à voir l'attestation d'agrément, qui précise le nombre d'enfants accueillis et leur âge. Sur Petit Nid, le badge « Vérifiée » signifie que l'équipe a contrôlé l'identité et l'agrément."),
        (f"Où se renseigner sur la garde d'enfants à {v} ?", f"Le relais petite enfance (RPE) de votre secteur informe gratuitement les parents sur les modes d'accueil, les démarches d'employeur et les aides. Le site monenfant.fr de la CAF recense aussi les modes d'accueil autour de {v}."),
    ]
    ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Petit Nid", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Assistantes maternelles dans l'Oise", "item": SITE + "/assistante-maternelle/"},
        {"@type": "ListItem", "position": 3, "name": v, "item": url}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    title = f"Assistante maternelle à {v} ({cp}) : tarifs, places et nounous · Petit Nid"
    desc = f"Trouver une assistante maternelle à {v} ({cp}) : tarif moyen de {eur(TAUX)} net de l'heure dans l'Oise, places disponibles dans la {epci}, crèches et MAM à proximité. Chiffres officiels CAF et Urssaf."
    k = []
    k.append((f'≈ {fam24}' if fam24 else '< 5', f"familles de {v} emploient une assistante maternelle (CAF, 2024)"))
    if pl_c:
        k.append((nb(float(pl_c)), f"places chez les assistantes maternelles à {v}, {f1(float(tx_c))} pour 100 enfants de moins de 3 ans"))
    else:
        k.append((f1(tx_i), f"places pour 100 enfants de moins de 3 ans dans l'intercommunalité (Oise : 37,3)"))
    k.append((eur(TAUX), "net de l'heure par enfant, moyenne de l'Oise en 2025 (Urssaf-Pajemploi)"))
    k.append((f'≈ {mois} €', "nets par mois pour 40 h par semaine, hors indemnités"))
    out = head(title, desc, url, ld)
    out += f'''
<section class="hero"><div class="wrap">
<nav class="crumb" aria-label="Fil d'Ariane"><a href="/">Accueil</a><span aria-hidden="true">/</span><a href="/assistante-maternelle/">Oise</a><span aria-hidden="true">/</span><span aria-current="page">{e(v)}</span></nav>
<h1>Assistante maternelle à {e(v)} <span>({cp})</span></h1>
<p class="lead">{e(v)} compte {nb(pop)} habitants et fait partie de la {e(epci)}. Environ {fam24 or 'moins de 5'} familles de la commune emploient une assistante maternelle, {evo}. Voici les chiffres officiels pour choisir votre mode de garde, et les nounous disponibles autour de chez vous.</p>
<a class="btn" href="/?ville={e(v)}#trouver"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>Voir les nounous autour de {e(v)}</a>
</div></section>
<section class="band"><div class="wrap">
<div class="kfig">{''.join(f'<div><strong>{a}</strong><span>{e(b)}</span></div>' for a, b in k)}</div>
<p class="note">Les familles sont comptées par la CAF à 5 près (allocataires du CMG assistante maternelle en décembre). Le tarif horaire n'est publié qu'à l'échelle du département.</p>
</div></section>
<section class="band soft"><div class="wrap two">
<div><span class="kick">Le coût réel</span><h2>Combien coûte une assistante maternelle à {e(v)} ?</h2>
<p>Le salaire net moyen d'une assistante maternelle dans l'Oise est de <b>{eur(TAUX)} par enfant et par heure</b> en 2025. Chaque assistante maternelle fixe librement son tarif : sur Petit Nid, il est affiché sur chaque profil avant tout contact.</p>
<p>À ce salaire s'ajoutent l'indemnité d'entretien, due pour chaque journée d'accueil, et les frais de repas si l'assistante maternelle les fournit. La CAF verse ensuite le complément de libre choix du mode de garde (CMG), dont le montant dépend de vos revenus.</p></div>
<div class="calc"><b>Exemple pour 40 h par semaine</b><dl><div><dt>Salaire net mensualisé</dt><dd>≈ {mois} €</dd></div><div><dt>Base</dt><dd>{eur(TAUX)} × 40 h × 52 sem. ÷ 12</dd></div></dl><p class="note">Hors indemnités d'entretien et de repas, avant aide de la CAF. Estimez votre reste à charge sur <a href="https://www.monenfant.fr" rel="noopener">monenfant.fr</a>.</p></div>
</div></section>
<section class="band"><div class="wrap">
<span class="kick">Accueil collectif</span><h2>Crèches et maisons d'assistants maternels près de {e(v)}</h2>
<p class="lead">Établissements enregistrés dans les registres publics (Sirene, RNA) à moins de 6 km. L'intercommunalité compte {nb(cr_i)} places en crèche ; tous modes d'accueil confondus, la couverture y est de {f1(txg_i)} places pour 100 enfants de moins de 3 ans.</p>
{('<ul class="sx">' + ''.join(f'<li><span class="k {x["k"]}">{"MAM" if x["k"]=="mam" else "Crèche"}</span><div><b>{e(x["n"])}</b><small>{e(x["c"])} · {f1(d)} km</small></div>{f"""<a href="{e(x["u"])}" rel="noopener" aria-label="Fiche officielle de {e(x["n"])}">Fiche officielle</a>""" if x.get("u") else ""}</li>' for d, x in st) + '</ul>') if st else '<p>Aucun établissement enregistré à moins de 6 km dans les registres publics.</p>'}
</div></section>
<section class="band soft"><div class="wrap faq"><div><span class="kick">Questions fréquentes</span><h2>Faire garder son enfant à {e(v)}</h2></div><div>
{''.join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(faq))}
</div></div></section>
<section class="band"><div class="wrap"><h2 class="h3">Assistantes maternelles dans les communes voisines</h2>
<ul class="vois">{''.join(f'<li><a href="/assistante-maternelle/{slug(n)}">{e(n)}<small>{f1(d)} km</small></a></li>' for d, n in vois)}</ul></div></section>
'''
    out += FOOT
    open(f'public/assistante-maternelle/{slug(v)}.html', 'w', encoding='utf-8').write(out)
    return url

urls = [page(v) for v in VILLES]

# page d'index
groups = {}
for v in VILLES: groups.setdefault(C[v]['epci_nom'], []).append(v)
idx = head("Assistante maternelle dans l'Oise : tarifs et places par ville · Petit Nid",
           "Trouver une assistante maternelle dans l'Oise : tarifs, places disponibles, crèches et MAM, ville par ville. Chiffres officiels CAF et Urssaf.",
           SITE + '/assistante-maternelle/',
           {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Petit Nid", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Assistantes maternelles dans l'Oise", "item": SITE + "/assistante-maternelle/"}]})
idx += f'''
<section class="hero"><div class="wrap"><nav class="crumb" aria-label="Fil d'Ariane"><a href="/">Accueil</a><span aria-hidden="true">/</span><span aria-current="page">Oise</span></nav>
<h1>Assistante maternelle dans l'Oise</h1><p class="lead">Tarifs, places et modes d'accueil, ville par ville. Petit Nid démarre autour de Compiègne et s'étend au reste du département pendant la bêta.</p></div></section>
<section class="band"><div class="wrap">{''.join(f'<h2 class="h3">{e(g)}</h2><ul class="vois">' + ''.join(f'<li><a href="/assistante-maternelle/{slug(n)}">{e(n)}<small>{C[n]["codes_postaux"].split(";")[0]}</small></a></li>' for n in vs) + '</ul>' for g, vs in groups.items())}</div></section>
'''
idx += FOOT
open('public/assistante-maternelle/index.html', 'w', encoding='utf-8').write(idx)

# plan du site
sm = open('public/sitemap.xml', encoding='utf-8').read()
sm = re.sub(r'\s*<url><loc>[^<]*/assistante-maternelle/[^<]*</loc>.*?</url>', '', sm)
add = ''.join(f'\n  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>' for u in [SITE + '/assistante-maternelle/'] + urls)
sm = sm.replace('\n</urlset>', add + '\n</urlset>')
open('public/sitemap.xml', 'w', encoding='utf-8').write(sm)
print(len(urls), 'pages')
