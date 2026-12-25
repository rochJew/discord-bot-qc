# Génère le catalogue intégré à la page principale à partir du catalogue de l'ami (accord donné).
# Source : outils/catalogue-source.json (copie de https://cleansheet-51b64-default-rtdb.firebaseio.com/state.json)
# Sortie : assets/catalogue.json + photos assets/catalogue/NNN.webp
# Liens convertis au format Boonbuy : boonbuy.com/product/{0=1688,1=Taobao,2=Weidian}/{id}?inviteCode=44O1KTNNK
# Usage : python3 outils/generer_catalogue.py   (pour mettre à jour : recopier state.json dans catalogue-source.json)
import json,re,io,base64,subprocess,urllib.parse,os
from PIL import Image
CODE='44O1KTNNK'
PLATEFORME={'ali_1688':0,'1688':0,'taobao':1,'weidian':2}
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
out=[];ko=[]
ordre=[a for a in arts if a.get('pinned')]+[a for a in arts if not a.get('pinned')]
for n,a in enumerate(ordre,1):
    lien=boonbuy(a.get('link',''))
    if not lien: ko.append(a.get('name')); continue
    f=f'assets/catalogue/{n:03d}.webp'
    ok=image(a.get('image',''),f)
    out.append({'nom':a.get('name','').strip(),'prix':str(a.get('price','')).strip(),'cat':(a.get('category') or '').strip(),
                'lien':lien,'img':f if ok else '','tiktok':VIDEOS.get(a.get('name','').strip(),'')})
json.dump(out,open('assets/catalogue.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
print(len(out),'articles | sans lien convertible :',ko)
