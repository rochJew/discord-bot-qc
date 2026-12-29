# Coupe une capture de vente Vinted pile sous le prix, puis l'enregistre en WebP 480 px de large.
# Marche avec l'ancien format (vues/favoris en gris) et le nouveau (vues/favoris en blanc) :
# on repère la bande verte « Vendu », puis la dernière ligne de texte en dessous (= le prix),
# et on coupe juste sous elle, avec la même petite marge pour toutes les images
# (si la capture est déjà coupée trop court, on complète avec la couleur du fond).
# Usage : python3 outils/couper_captures.py <capture.png|webp|jpg> <assets/produits/pNN.webp> [...]
#         (par paires : capture puis destination ; une image déjà dans assets/produits peut être
#          donnée comme capture ET destination pour la recadrer)
import sys
import numpy as np
from PIL import Image
LARGEUR=480
MARGE=0.025          # marge sous le prix, en part de la largeur (12 px sur 480)

def couper(src,dst):
    im=Image.open(src).convert('RGB'); w,h=im.size
    rgb=np.asarray(im).astype(int); gris=rgb.mean(2)
    vert=(rgb[:,:,1]-rgb[:,:,0]>60)&(rgb[:,:,1]>120)
    lignes_vertes=np.where(vert.sum(1)>w*0.4)[0]
    if not len(lignes_vertes): raise SystemExit(f'{src} : bande « Vendu » introuvable')
    fin=int(lignes_vertes.max())
    zone=slice(int(w*0.03),int(w*0.06))
    fond=int(np.median(gris[fin+5:,zone])); couleur=tuple(int(v) for v in np.median(rgb[fin+5:,zone].reshape(-1,3),0))
    texte=(gris[:,int(w*0.05):int(w*0.7)]>fond+60).sum(1)>max(2,w//400)
    rangs=[y for y in range(fin+3,h) if texte[y]]
    if not rangs: raise SystemExit(f'{src} : prix introuvable sous la bande « Vendu »')
    bas=rangs[-1]+1+round(w*MARGE)
    out=Image.new('RGB',(w,bas),couleur); out.paste(im.crop((0,0,w,min(h,bas))),(0,0))
    out=out.resize((LARGEUR,round(bas*LARGEUR/w)),Image.LANCZOS)
    out.save(dst,'WEBP',quality=80,method=6)
    print(f'{dst} : {w}x{h} → coupée à y={bas} ({"complétée" if bas>h else "ok"}) → {out.size[0]}x{out.size[1]}')

a=sys.argv[1:]
if not a or len(a)%2: raise SystemExit(__doc__ or 'Usage : couper_captures.py <capture> <destination> [...]')
for i in range(0,len(a),2): couper(a[i],a[i+1])
