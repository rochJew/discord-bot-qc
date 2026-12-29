# Génère le catalogue intégré au site à partir du catalogue d'un ami créateur (accord donné).
# Source : outils/catalogue-source.json (copie de https://cleansheet-51b64-default-rtdb.firebaseio.com/state.json)
# Sortie : assets/catalogue.json + photos assets/catalogue/NNN.webp
# Liens convertis au format Boonbuy : boonbuy.com/product/{0=1688,1=Taobao,2=Weidian}/{id}?inviteCode=44O1KTNNK
# Rangement : catégorie (onglets) puis rubrique (sous-titres), coloris d'un même produit côte à côte.
# Usage : python3 outils/generer_catalogue.py   (pour mettre à jour : recopier state.json dans catalogue-source.json)
import json,re,io,base64,subprocess,urllib.parse,os
from PIL import Image
CODE='44O1KTNNK'
PLATEFORME={'ali_1688':0,'1688':0,'taobao':1,'weidian':2}

# Onglets, dans l'ordre d'affichage, et leurs rubriques
CATEGORIES=[
  ('👕 Vêtements',['Pulls, zips & cardigans','T-shirts, chemises & longsleeves','Jeans & pantalons','Shorts','Ensembles en lin','Autres vêtements']),
  ('🧥 Vestes',['Vestes','Doudounes & sans manches']),
  ('🪩 Tenues de soirée',['Tenues de soirée']),
  ('🃏 Cartes Pokémon',['Cartes Pokémon']),
]
ORDRE_RUBRIQUES=[r for _,rs in CATEGORIES for r in rs]
CAT_DE={r:c for c,rs in CATEGORIES for r in rs}

def rubrique(nom,cat_source):
    n=nom.lower(); c=cat_source.lower()
    if 'accessoire' in c or 'pokemon' in n or 'pokémon' in n: return 'Cartes Pokémon'
    if 'soirée' in c: return 'Tenues de soirée'
    if 'doudoune' in n or 'sans manche' in n: return 'Doudounes & sans manches'
    if 'veste' in c or n.startswith('veste'): return 'Vestes'
    if 'ensemble' in n or 'esemble' in n: return 'Ensembles en lin'
    if 'short' in n: return 'Shorts'
    if re.search(r'jean|pantalon|jogging',n): return 'Jeans & pantalons'
    if re.search(r'cardigan|zip|pull',n): return 'Pulls, zips & cardigans'
    if re.search(r't-?shirt|long ?sleeve|henley|chemise|polo',n): return 'T-shirts, chemises & longsleeves'
    return 'Autres vêtements'

# Dans une rubrique : articles du même type regroupés, dans cet ordre
TYPES={
  'Pulls, zips & cardigans':[r'cardigan',r'half zip|demi-col',r'zip',r'pull'],
  'T-shirts, chemises & longsleeves':[r't-shirt',r'henley',r'longsleeve',r'chemise'],
  'Jeans & pantalons':[r'jean',r'pantalon',r'jogging'],
  'Vestes':[r'veste en jean',r'basic',r'légère',r'moumoute'],
  'Doudounes & sans manches':[r'doudoune',r'sans manche'],
}
def type_index(nom,rub):
    for i,p in enumerate(TYPES.get(rub,[])):
        if re.search(p,nom.lower()): return i
    return 99

# Noms précisés d'après les photos (clé = id de l'article dans la source)
NOMS={
  '1785709550617':'Zip - coupe parfaite noir','1785708951103':'Zip - coupe parfaite gris',
  '1796906093617fg87':'Cardigan noir et gris clair','1796906093617xe4f':'Cardigan noir et gris foncé',
  '17933871051996da5':'Longsleeve à carreaux noir','17933871051995kpk':'Longsleeve à carreaux bleu marine',
  '1797808063976w3li':'Chemise à carreaux noire','1797808063976ojbo':'Chemise à carreaux beige','1797808063976wda4':'Chemise à carreaux bleue',
}
CORRECTIONS=[(r'\bEsemble\b','Ensemble'),(r'authetique','authentique'),(r'\b[Pp]okemon\b','Pokémon'),(r'\ba rayure\b','à rayures'),
  (r'\ba carreaux\b','à carreaux'),(r'\ba motif\b','à motif'),(r'\bTshirt\b','T-shirt'),(r'\b[Ll]ong ?sleeve\b','Longsleeve'),
  (r'\bpeche\b','pêche'),(r'\bspeciale\b','spéciale'),(r'[Vv]este bien habillé \(style ZARA\)','Veste habillée (style Zara)'),
  (r'[Vv]este habillé\b','Veste habillée'),(r'\s+',' ')]
def propre(a):
    nom=NOMS.get(str(a.get('id')),(a.get('name') or '').strip())
    for p,r in CORRECTIONS: nom=re.sub(p,r,nom)
    nom=nom.strip()
    return nom[:1].upper()+nom[1:]

src=json.load(open('outils/catalogue-source.json',encoding='utf-8'))
arts=src['articles']; arts=list(arts.values()) if isinstance(arts,dict) else arts
os.makedirs('assets/catalogue',exist_ok=True)
def boonbuy(link):
    q=urllib.parse.parse_qs(urllib.parse.urlparse(link).query)
    pid=q.get('id',[None])[0]; st=(q.get('shop_type',[''])[0]).lower()
    if pid is None or st not in PLATEFORME: return None
    return f'https://boonbuy.com/product/{PLATEFORME[st]}/{pid}?inviteCode={CODE}'
def image(url,dest):
    if os.path.exists(dest): return True
    try:
        if url.startswith('data:'): data=base64.b64decode(url.split(',',1)[1])
        else: data=subprocess.run(['curl','-sSL','--retry','3','--max-time','40',url],capture_output=True,check=True).stdout
        im=Image.open(io.BytesIO(data)).convert('RGB'); w=480; im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        im.save(dest,'WEBP',quality=78,method=6); return True
    except Exception as e: print('  image ratée :',url[:70],e); return False
# Vidéos : celles de Clark (outils/catalogue-videos.json : {"nom de l'article": "lien TikTok"}), pas celles de la source
try: VIDEOS=json.load(open('outils/catalogue-videos.json',encoding='utf-8'))
except FileNotFoundError: VIDEOS={}
out=[];ko=[];premier={}
ordre=[a for a in arts if a.get('pinned')]+[a for a in arts if not a.get('pinned')]
for n,a in enumerate(ordre,1):
    lien=boonbuy(a.get('link',''))
    if not lien: ko.append(a.get('name')); continue
    f=f'assets/catalogue/{n:03d}.webp'
    ok=image(a.get('image',''),f)
    nom=propre(a); rub=rubrique(nom,a.get('category') or '')
    premier.setdefault(lien,n)
    out.append({'nom':nom,'prix':str(a.get('price','')).strip(),'cat':CAT_DE[rub],'rubrique':rub,
                'lien':lien,'img':f if ok else '','tiktok':VIDEOS.get(nom,VIDEOS.get((a.get('name') or '').strip(),'')),'_n':n})
out.sort(key=lambda x:(ORDRE_RUBRIQUES.index(x['rubrique']),type_index(x['nom'],x['rubrique']),premier[x['lien']],x['_n']))
for x in out: del x['_n']
json.dump(out,open('assets/catalogue.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
from collections import Counter
print(len(out),'articles | sans lien convertible :',ko)
for r,k in Counter(x['rubrique'] for x in out).items(): print(f'  {CAT_DE[r]} > {r} : {k}')
# Adresses des images versionnées (?v=empreinte) : une image remplacée se recharge tout de suite chez les visiteurs
import subprocess,sys;subprocess.run([sys.executable,'outils/versionner.py'],check=True)
