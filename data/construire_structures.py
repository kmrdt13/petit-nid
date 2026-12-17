import json,re,sys,unicodedata,importlib.util
spec=importlib.util.spec_from_file_location('b','data/titre_et_communes.py')
src=open('data/titre_et_communes.py').read().split('sir=json.load')[0]
ns={};exec(src,ns);title=ns['title'];fold=ns['fold'];com=ns['com'];cominsee=ns['cominsee'];A=ns['A']
d=json.load(open('/tmp/work/api_8891A.json'))
out=[];seen=set();skip=[]
for s,x in d.items():
    u,e=x['u'],x['e']
    if e.get('statut_diffusion_etablissement')!='O': skip.append(('nd',s));continue
    ens=(e.get('liste_enseignes') or [None])[0] or e.get('nom_commercial')
    if u['nature_juridique']=='1000' and not ens: skip.append(('EI',s));continue
    nom=ens or u['nom_raison_sociale'] or u['nom_complet']
    mp=re.search(r'\(([^)]+)\)\s*$',u['nom_complet'] or '')
    if not ens and mp: nom=mp.group(1)
    nom=re.sub(r'^(ASS|ASSOC|ASSOCIATION)\s+','',nom,flags=re.I)
    nf=' '.join(fold(nom+' '+(u['nom_complet'] or '')))
    if re.search(r'\brelais\b|\bram\b|\brpe\b|lieu d accueil enfant|\blaep\b|centre social',nf): skip.append(('rpe',nom));continue
    if re.search(r'babychou|kangourou|family sphere|domicile|bebe services|o2 |shiva|\bservices?\b',nf): skip.append(('gad',nom));continue
    mam=nf.split() and any(' '.join(fold(l.split('\t')[1]))==' '.join(fold(nom)) for l in open('data/rna_mam_oise.tsv')) or bool(re.search(r"ass mats|assistantes? maternelles?|"+"x^",nf)) or bool(re.search(r'\bmam\b|maison d.?assistant|maison des assistant',nf))
    k='mam' if mam else 'creche';t=''
    if k=='creche':
        if 'micro' in nf: t='Micro-crèche'
        elif 'halte' in nf: t='Halte-garderie'
        elif 'multi' in nf: t='Multi-accueil'
        elif 'familial' in nf: t='Crèche familiale'
        if u['nature_juridique'][:2] in('72','73','74'): t=(t+' · ' if t else '')+'publique'
    if re.search(r'\bchez\b|\bmme\b|\bmadame\b|\bmonsieur\b|\bmr\b|\bapp?t?\b|\bappartement\b|\betage\b|\bbat\b',' '.join(fold(e['adresse']))): skip.append(('home',nom));continue
    if re.search(r'sitter|sitting|event|anniversaire',nf): skip.append(('gad',nom));continue
    c=cominsee.get(e['commune'],title(e['libelle_commune']))
    a=e['adresse'];m=re.match(r'^(.*?)\s*(\d{5})\s+(.*)$',a)
    rue=title(m.group(1)) if m else ''
    rue=re.sub(r'^(\d+\w?) ',r'\1 ',rue)
    addr=(rue+', ' if rue else '')+e['code_postal']+' '+c
    try:
        lat,lon=float(e['latitude']),float(e['longitude']);ex=True
    except: 
        if c not in com: continue
        lat,lon=com[c];ex=False
    n=title(nom) if nom.isupper() else nom
    out.append({'id':'s'+s,'k':k,'t':t,'n':n,'c':c,'a':addr,'e':ex,'lat':round(lat,5),'lon':round(lon,5),'src':'Sirene (Insee), SIRET '+s,'u':'https://annuaire-entreprises.data.gouv.fr/etablissement/'+s,'d':(e.get('date_creation') or '')[:4]})
    seen.add(' '.join(fold(nom)))
for line in open('data/rna_mam_oise.tsv'):
    w,n,c=line.rstrip('\n').split('\t');nf=' '.join(fold(n))
    if nf in seen or any(nf in z for z in seen): continue
    if c not in com: continue
    lat,lon=com[c]
    out.append({'id':'r'+w,'k':'mam','t':'','n':title(n),'c':c,'a':A.get(w,''),'e':False,'lat':lat,'lon':lon,'src':"Registre national des associations (RNA), n° "+w,'u':'','d':''})
json.dump({'maj':'2026-12-17','sources':["Base Sirene (Insee) via l'API Recherche d'entreprises (api.gouv.fr), établissements actifs et diffusibles de l'Oise, activité 88.91A « accueil de jeunes enfants », Licence Ouverte 2.0","Répertoire national des associations (RNA), associations actives de l'Oise dont l'objet est une maison d'assistants maternels, Licence Ouverte 2.0"],'s':out},open(sys.argv[1],'w'),ensure_ascii=False,separators=(',',':'))
from collections import Counter
print(len(out),Counter(x['k'] for x in out),Counter(z[0] for z in skip))
print([z[1] for z in skip if z[0]=='rpe'])
