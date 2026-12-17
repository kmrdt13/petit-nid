import json,requests,time,re,unicodedata
s=json.load(open('public/structures.json'))
def f(x): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',x.lower()).encode('ascii','ignore').decode())
import csv
CI={r['commune']:r['code_insee'] for r in csv.DictReader(open('/mnt/project-files/donnees-assmat-oise/oise_communes_assmat.csv'))}
COM={r['commune']:(float(r['latitude']),float(r['longitude'])) for r in csv.DictReader(open('/mnt/project-files/donnees-assmat-oise/oise_communes_assmat.csv'))}
hit=0
for x in s['s']:
    if x['e'] or x['k']!='mam': continue
    q=re.sub(r'^MAM\s+','',x['n'],flags=re.I)
    r=requests.get('https://recherche-entreprises.api.gouv.fr/search',params={'q':x['n'],'departement':'60','per_page':5},timeout=30).json()
    time.sleep(0.3)
    for u in r.get('results',[]):
        if f(q) not in f(u['nom_complet']): continue
        for e in u.get('matching_etablissements',[])+[u['siege']]:
            if str(e.get('commune',''))==CI.get(x['c']) and e.get('etat_administratif')=='A' and e.get('latitude') and str(e.get('commune','')).startswith('60') and e.get('statut_diffusion_etablissement','O')=='O' and not re.search(r'\bchez\b|\bmme\b|\bm\b|\bapp',e['adresse'].lower()):
                x['lat'],x['lon']=round(float(e['latitude']),5),round(float(e['longitude']),5);x['e']=True
                m=re.match(r'^(.*?)\s*(\d{5})\s+(.*)$',e['adresse'])
                x['a']=(m.group(1).title()+', ' if m and m.group(1) else '')+e['code_postal']+' '+x['c']
                x['src']+=' ; adresse : Sirene, SIRET '+e['siret'];x['u']='https://annuaire-entreprises.data.gouv.fr/etablissement/'+e['siret']
                hit+=1;print('OK',x['n'],'|',x['a']);break
        if x['e']: break
for x in s['s']:
    if re.search(r'\b(mme|mr|m\.|monsieur|madame|chez)\b',x['a'],re.I):
        x['a']='';x['e']=False;x['lat'],x['lon']=COM[x['c']];print('fix',x['n'])
json.dump(s,open('public/structures.json','w'),ensure_ascii=False,separators=(',',':'))
print(hit,sum(1 for x in s['s'] if not x['e']))
