import json,csv,sys,unicodedata,re
from pyproj import Transformer
T=Transformer.from_crs(2154,4326,always_xy=True)
com={r['commune']:(float(r['latitude']),float(r['longitude'])) for r in csv.DictReader(open('/mnt/project-files/donnees-assmat-oise/oise_communes_assmat.csv'))}
cominsee={r['code_insee']:r['commune'] for r in csv.DictReader(open('/mnt/project-files/donnees-assmat-oise/oise_communes_assmat.csv'))}
def fold(s): return re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).split()
TV={'RUE':'rue','AV':'avenue','BD':'boulevard','PL':'place','CHE':'chemin','ALL':'allée','IMP':'impasse','RTE':'route','SQ':'square','RES':'résidence','CRS':'cours','QUA':'quartier','SEN':'sentier','PAS':'passage','ZA':'ZA','ZI':'ZI','LOT':'lotissement','HAM':'hameau','CHS':'chaussée','PRV':'parvis','PROM':'promenade','QU':'quai','RPT':'rond-point','VOI':'voie','CTRE':'centre','FG':'faubourg','PARC':'parc','MAIL':'mail','TSSE':'terrasse','SQ':'square'}
def title(s):
    s=(s or '').strip().lower()
    out=re.sub(r"(^|[\s\-(\"«.])([a-zà-ÿœ])",lambda m:m.group(1)+m.group(2).upper(),s)
    for w in [' De ',' Du ',' Des ',' La ',' Le ',' Les ',' Et ',' Aux ',' Au ',' En ',' Sur ',' Sous ']:
        out=out.replace(w,w.lower())
    out=re.sub(r"\bMam\b",'MAM',out);out=re.sub(r"\bM\.a\.m\b",'M.A.M',out);out=out.replace("D'MAM","d'MAM")
    return out
A={'W603007830': '19 rue du Marais, 60280 Clairoix', 'W603003966': '321 rue Georges Clemenceau, 60280 Margny-lès-Compiègne', 'W603003618': '12 rue Evette, 60200 Compiègne', 'W603007115': '3 square Blaise Pascal, 60200 Compiègne', 'W603003475': '148 rue des Vignes, 60880 Jaux', 'W603007345': "29 impasse du Pont à l'Âne, 60880 Armancourt", 'W604009686': "Avenue d'Orléans, 60500 Chantilly"}
sir=json.load(open('/tmp/work/sirene_oise_8891A.json'))
import os; ul=json.load(open('/tmp/work/ul.json')) if os.path.exists('/tmp/work/ul.json') else {}
out=[];seen=set()
for r in sir:
    if r['statutDiffusionEtablissement']!='O': continue
    nom=r['enseigne1Etablissement'] or r['denominationUsuelleEtablissement'] or (ul.get(r['siren'],{}).get('n'))
    if not nom: continue
    cj=ul.get(r['siren'],{}).get('cj','')
    nf=' '.join(fold(nom))
    mam=bool(re.search(r'\bmam\b|maison d.?assistant|maison des assistant',nf))
    if re.search(r'\brelais\b|\bram\b|\brpe\b|lieu d accueil enfant|laep',nf): continue
    k='mam' if mam else 'creche'
    t=''
    if k=='creche':
        if 'micro' in nf: t='Micro-crèche'
        elif 'halte' in nf: t='Halte-garderie'
        elif 'multi' in nf: t='Multi-accueil'
        elif 'familial' in nf: t='Crèche familiale'
        if cj.startswith('72') or cj.startswith('73') or cj.startswith('74'): t=(t+' · ' if t else '')+'publique'
    n=r['numeroVoieEtablissement'] or ''
    rue=' '.join(x for x in [n+(r['indiceRepetitionEtablissement'] or '').lower(),TV.get(r['typeVoieEtablissement'] or '',(r['typeVoieEtablissement'] or '').lower()),title(r['libelleVoieEtablissement'])] if x).strip()
    c=cominsee.get(r['codeCommuneEtablissement'],title(r['libelleCommuneEtablissement']))
    a=(rue+', ' if rue else '')+(r['codePostalEtablissement'] or '')+' '+c
    try:
        x,y=float(r['coordonneeLambertAbscisseEtablissement']),float(r['coordonneeLambertOrdonneeEtablissement']);lon,lat=T.transform(x,y)
        if not(48.8<lat<49.9 and 1.6<lon<3.3): raise ValueError
        ex=True
    except Exception:
        if c not in com: continue
        lat,lon=com[c];ex=False
    out.append({'id':'s'+r['siret'],'k':k,'t':t,'n':title(nom) if nom.isupper() else nom,'c':c,'a':a if ex or rue else '','lat':round(lat,5),'lon':round(lon,5),'e':ex,'src':'Sirene (Insee), SIRET '+r['siret'],'u':'https://annuaire-entreprises.data.gouv.fr/etablissement/'+r['siret'],'d':(r['dateCreationEtablissement'] or '')[:4]})
    seen.add(nf)
# RNA MAM
for line in open('/tmp/work/rna_mam.tsv'):
    w,n,c=line.rstrip('\n').split('\t')
    nf=' '.join(fold(n))
    if any(nf in s or s.endswith(nf) for s in seen): continue
    if c not in com: print('no commune',c,file=sys.stderr);continue
    lat,lon=com[c]
    out.append({'id':'r'+w,'k':'mam','t':'','n':title(n),'c':c,'a':A.get(w,''),'lat':lat,'lon':lon,'e':False,'src':"Registre national des associations (RNA), n° "+w,'u':'','d':''})
json.dump({'maj':'2026-12-15','sources':['Base Sirene des entreprises et de leurs établissements, Insee, stock du 1er décembre 2026, Licence Ouverte 2.0, établissements actifs de l\'Oise, activité 88.91A (accueil de jeunes enfants), diffusibles','Répertoire national des associations (RNA), ministère de l\'Intérieur, Licence Ouverte 2.0, associations actives de l\'Oise dont l\'objet est une maison d\'assistants maternels'],'s':out},open(sys.argv[-1] if sys.argv[-1].endswith('.json') else '/tmp/work/structures.json','w'),ensure_ascii=False,separators=(',',':'))
from collections import Counter
print(len(out),Counter(x['k'] for x in out),sum(1 for x in out if x['a']))
