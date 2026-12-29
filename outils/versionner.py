"""Ajoute ?v=<empreinte> aux fichiers de assets/ cités par les pages et par assets/catalogue.json.

Pourquoi : _headers dit aux téléphones de garder assets/ en mémoire 1 jour. Une image remplacée
sous le même nom (ex. assets/produits/p01.webp) resterait donc l'ancienne chez les visiteurs.
Avec l'empreinte, l'adresse change dès que le fichier change : le téléphone recharge tout de suite.

Usage (depuis la racine du dépôt) : python3 outils/versionner.py
Lancé automatiquement à la fin de generer_produits.py et generer_catalogue.py."""
import hashlib, os, re

PAGES = ['index.html', 'catalogue.html', 'produits.html', 'ouvrir.html', 'boutiques.html']
DANS_PAGE = re.compile(r'''((?:src|href)="|url\()(assets/[^"'?)#\s]+)(\?v=[\w.-]*)?''')
DANS_JSON = re.compile(r'"(assets/[^"?]+)(\?v=[\w.-]*)?"')
_vu = {}

def empreinte(chemin):
    if chemin not in _vu:
        _vu[chemin] = hashlib.md5(open(chemin, 'rb').read()).hexdigest()[:8]
    return _vu[chemin]

def remplacer(regex, texte, debut, fin):
    def f(m):
        chemin = m.group(fin)
        if not os.path.isfile(chemin):
            return m.group(0)
        return (m.group(1) if debut else '"') + chemin + '?v=' + empreinte(chemin) + ('' if debut else '"')
    return regex.sub(f, texte)

def fichier(nom, regex, debut, fin):
    if not os.path.isfile(nom):
        return
    avant = open(nom, encoding='utf-8').read()
    apres = remplacer(regex, avant, debut, fin)
    if apres != avant:
        open(nom, 'w', encoding='utf-8').write(apres)
    print(f'versionner : {nom} ({len(regex.findall(apres))} fichiers)')

if __name__ == '__main__':
    for p in PAGES:
        fichier(p, DANS_PAGE, True, 2)
    fichier('assets/catalogue.json', DANS_JSON, False, 1)
