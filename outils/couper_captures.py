# Coupe chaque capture Vinted juste sous le prix de vente (lu par OCR), puis l'enregistre
# en WebP 480 px de large dans assets/produits/pNN.webp.
# Usage : python3 outils/couper_captures.py <dossier_captures_png> [assets/produits]
# Les captures doivent s'appeler pNN_1.png (NN = numéro du produit, dans l'ordre du Google Doc).
import sys,re,glob,os
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
src=sys.argv[1]; dst=sys.argv[2] if len(sys.argv)>2 else 'assets/produits'
ocr=RapidOCR()
PRIX=re.compile(r'^\s*\d{1,4}[,.]\d{2}')  # « € » est parfois mal lu : on repère le montant 00,00
for f in sorted(glob.glob(os.path.join(src,'p*_1.png'))):
    n=int(re.search(r'p(\d+)_1',f).group(1))
    im=Image.open(f).convert('RGB'); W,H=im.size
    res,_=ocr(f)
    # 1er prix sous la photo (le bandeau « Vendu » est à mi-hauteur) : c'est le prix de vente
    lignes=sorted([(min(p[1] for p in box),max(p[1] for p in box),txt) for box,txt,_ in (res or []) if PRIX.search(txt) and 'incl' not in txt.lower()])
    lignes=[l for l in lignes if l[0]>H*0.45]
    if not lignes:  # montant illisible (ex. « 9,00 € » lu « 3 00'6 ») : 1re ligne chiffrée qui n'est ni vues ni favoris
        lignes=sorted([(min(p[1] for p in box),max(p[1] for p in box),txt) for box,txt,_ in (res or [])
                       if min(p[1] for p in box)>H*0.45 and re.search(r'\d',txt) and not re.search(r'vue|favori|mm|cm|ans|taille',txt,re.I)])
    if not lignes: print(f'p{n:02d} : prix non trouvé, capture gardée entière'); bas=H
    else:
        y0,y1,txt=lignes[0]; bas=min(H,int(y1+max(8,(y1-y0)*0.45)))
        suivantes=[min(p[1] for p in box) for box,_,_ in (res or []) if min(p[1] for p in box)>y1-2]
        if suivantes: bas=min(bas,int(min(suivantes))-3)   # ne jamais mordre sur la ligne suivante
        print(f'p{n:02d} : prix « {txt} » -> coupe à {bas}/{H}px')
    c=im.crop((0,0,W,bas)); w=480; c=c.resize((w,round(c.height*w/c.width)),Image.LANCZOS)
    c.save(os.path.join(dst,f'p{n:02d}.webp'),'WEBP',quality=80,method=6)
