# Génère produits.html à partir de la liste P (nom, lien Boonbuy, prix achat, prix revente, note).
# Photos : assets/produits/pNN.webp = captures Vinted entières du Google Doc (preuve de vente), 480 px de large.
# Usage : python3 outils/generer_produits.py (depuis la racine du dépôt)
# Nouvelles ventes : Google Doc de Clark (lien Boonbuy + prix d'achat, puis capture(s) Vinted) :
#   https://docs.google.com/document/d/11di5bU95UzZ-aldsD1FFYSkrWW4icBmZubrlOb-y4LE
#   lecture : …/export?format=html (images en base64) ; liens boonbuy.cc → boonbuy.com/product/…
#   chaque capture : python3 outils/couper_captures.py capture.png assets/produits/pNN.webp
import html
E=html.escape
TUTO='https://vm.tiktok.com/ZGd47oqVL/'
BOON='https://boonbuy.com/register?inviteCode=44O1KTNNK'  # même format que le lien Beacons (passe dans TikTok)
# (nom, lien fournisseur Boonbuy, prix d'achat, prix de revente Vinted, note)
P=[("Peluche canette","https://boonbuy.com/product/1/0000TZgIbxTINcUiCo_ldT11jZM7PUhiAudQm8boORnFCeQ?inviteCode=44O1KTNNK","2 €","16 à 22 €",""),
 ("Montre squelette rouge","https://boonbuy.com/product/0/976649825051?inviteCode=44O1KTNNK","5 €","20 €",""),
 ("Tapis chat","https://boonbuy.com/product/0/1068009054839?inviteCode=44O1KTNNK","1 €","29 €",""),
 ("Montre style Casio","https://boonbuy.com/product/0/860363172329?inviteCode=44O1KTNNK","1 €","10,99 €",""),
 ("Tapis vinyle","https://boonbuy.com/product/0/1058185188862?inviteCode=44O1KTNNK","2 €","17 €",""),
 ("Tapis de bureau japonais","https://boonbuy.com/product/0/1016957681993?inviteCode=44O1KTNNK","1 €","15 €",""),
 ("Tapis billet","https://boonbuy.com/product/0/1054922827037?inviteCode=44O1KTNNK","1 €","18 €",""),
 ("Chapka à lunettes","https://boonbuy.com/product/0/982360180764?inviteCode=44O1KTNNK","4 €","41 €",""),
 ("Montre Japan Style","https://boonbuy.com/product/0/931343883191?inviteCode=44O1KTNNK","5 €","59,99 €",""),
 ("Tapis de souris XXL manga","https://boonbuy.com/product/0/974297223532?inviteCode=44O1KTNNK","1 €","22,50 €",""),
 ("Ceinture « La Cène »","https://boonbuy.com/product/0/1060784004184?inviteCode=44O1KTNNK","1 €","10 €",""),
 ("Veste zippée réversible","https://boonbuy.com/product/0/976871335998?inviteCode=44O1KTNNK","8 €","27 €",""),
 ("Sweat col polo","https://boonbuy.com/product/0/1079658677353?inviteCode=44O1KTNNK","15 €","40 €",""),
 ("Hoodie zippé California","https://boonbuy.com/product/0/1092759675939?inviteCode=44O1KTNNK","6 €","40 €",""),
 ("Ceinture boucle chromée","https://boonbuy.com/product/0/1043520969946?inviteCode=44O1KTNNK","1 €","9 €",""),
 # Ventes du Google Doc « nouvelles ventes » (déc. 2026). Une vente = une ligne (et une capture pNN) :
 # un produit vendu plusieurs fois apparaît plusieurs fois, avec le badge « Vendu N× ».
 ("Veste Chicago rouge","https://boonbuy.com/product/0/1060712410269?inviteCode=44O1KTNNK","11 €","40 €",""),
 ("Veste Chicago rouge","https://boonbuy.com/product/0/1060712410269?inviteCode=44O1KTNNK","11 €","40 €",""),
 ("Ceinture boucle DVD","https://boonbuy.com/product/0/981485750777?inviteCode=44O1KTNNK","1 €","11,98 €",""),
 ("Ceinture Windows","https://boonbuy.com/product/0/1074234279299?inviteCode=44O1KTNNK","1 €","13,50 €","")]
# Nombre de ventes quand il dépasse le nombre de captures (ex. peluche vendue 3 fois, 1 seule capture)
VENTES={1:3}
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>'
# Captures au nouvel affichage Vinted (vues/favoris en blanc) : numéros des produits de P.
# Sur la page : d'abord les ventes à l'ancien affichage, puis un intitulé, puis le nouvel affichage.
# Toute nouvelle capture est au nouvel affichage : ajouter son numéro ici.
NOUVEAU_FORMAT={1,2,3,4,7,8,10,16,17,18,19}
ANCIENS=[k for k in range(1,len(P)+1) if k not in NOUVEAU_FORMAT]
NOUVEAUX=[k for k in range(1,len(P)+1) if k in NOUVEAU_FORMAT]
SEPARATEUR='''      <div class="fmt-sep" role="separator"><b>Nouvel affichage Vinted</b><span>Au-dessus : mes ventes d'avant le changement d'affichage de Vinted.</span></div>'''
from PIL import Image
# hauteur réelle de chaque capture (coupée sous le prix) : la carte s'arrête pile sous le prix
HAUTEUR={k:Image.open(f'assets/produits/p{k:02d}.webp').size[1] for k in range(1,len(P)+1)}
cards=[]
for pos,i in enumerate(ANCIENS+NOUVEAUX,1):
    n,u,a,v,note=P[i-1]
    nb=max(VENTES.get(i,0),sum(1 for q in P if q[1]==u))
    badge=f'<span class="multi">Vendu {nb}×</span>' if nb>1 else ''
    if i==(NOUVEAUX[0] if NOUVEAUX else None) and ANCIENS: cards.append(SEPARATEUR)
    cards.append(f'''      <a class="prod" style="--i:{pos}" href="{u}" target="_blank" rel="noopener" data-umami-event="Produit : {E(n)}">
        <span class="prod-img">{badge}<img src="assets/produits/p{i:02d}.webp" alt="{E(n)} : capture de la vente sur Vinted" width="480" height="{HAUTEUR[i]}" loading="{'eager' if pos<=4 else 'lazy'}" decoding="async"></span>
        <span class="prod-body">
          <b>{E(n)}</b>{f'<small>{E(note)}</small>' if note else ''}
          <span class="prices"><span class="buy"><i>Acheté</i>{E(a)}</span><span class="sell"><i>Revendu</i>{E(v)}</span></span>
          <span class="go">Voir le fournisseur{ARROW}</span>
        </span>
      </a>''')
page=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0c0a08">
<meta name="description" content="Les produits que j'achète en Chine et revends sur Vinted, avec la preuve de chaque vente et le lien du fournisseur.">
<title>Clark — Mes produits</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;900&family=IBM+Plex+Mono:wght@500&display=swap">
<style>
/* Page produits HonneyClarck : même identité que le site, ambiance orange */
:root{{--night:#0b0a0c;--card:rgba(22,20,24,.82);--line:#33291f;--fg:#f6efe6;--muted:#a69d93;--or:#ff8c00;--or2:#e8501a;
  --display:"Rubik",system-ui,sans-serif;--mono:"IBM Plex Mono",ui-monospace,monospace;color-scheme:dark}}
*{{box-sizing:border-box}}html,body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}
body{{background:var(--night);color:var(--fg);font-family:var(--display);font-size:15px;line-height:1.45;min-height:100%;overflow-x:hidden;
  padding:env(safe-area-inset-top,0px) max(16px,env(safe-area-inset-right,0px)) calc(48px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px))}}
.sky{{position:fixed;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(70% 40% at 50% 100%,rgba(210,100,0,.22),transparent 70%),radial-gradient(50% 35% at 100% 10%,rgba(255,140,0,.10),transparent 70%),linear-gradient(180deg,#120e0b 0%,var(--night) 45%,#140d08 100%)}}
.wrap{{max-width:920px;margin:0 auto;display:flex;flex-direction:column;gap:24px}}
.open-tip{{position:relative;z-index:2;display:flex;align-items:center;gap:10px;margin:10px 0 0;padding:9px 12px;border-radius:12px;font-size:12.5px;line-height:1.35;background:rgba(22,20,24,.92);border:1px solid var(--or);box-shadow:0 0 0 3px rgba(255,140,0,.15)}}
.open-tip b{{color:#fff;white-space:nowrap}}
.ot-ico{{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;font-size:18px;font-weight:900;color:#fff;background:linear-gradient(160deg,#ffa133,var(--or2))}}
/* Bandeau photo + nom */
.hero{{position:relative;margin:0 calc(-1 * max(16px,env(safe-area-inset-left,0px)))}}
.banner{{position:relative;height:300px;background:url(assets/banniere-produits.webp) center 45%/cover;
  -webkit-mask-image:linear-gradient(180deg,#000 0%,#000 50%,rgba(0,0,0,.7) 70%,transparent 100%);mask-image:linear-gradient(180deg,#000 0%,#000 50%,rgba(0,0,0,.7) 70%,transparent 100%)}}
@media (min-width:520px){{.banner{{height:340px;-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 50%,rgba(0,0,0,.7) 70%,transparent 100%),linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);-webkit-mask-composite:source-in;
  mask-image:linear-gradient(180deg,#000 0%,#000 50%,rgba(0,0,0,.7) 70%,transparent 100%),linear-gradient(90deg,transparent,#000 12%,#000 88%,transparent);mask-composite:intersect}}}}
.banner::after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,8,10,.25) 0%,transparent 30%,rgba(8,8,10,.4) 75%,rgba(8,8,10,.6) 100%)}}
.hero-top{{position:absolute;top:14px;left:max(16px,env(safe-area-inset-left,0px));right:max(16px,env(safe-area-inset-right,0px));z-index:2;display:flex;align-items:center;justify-content:space-between;gap:10px}}
.back{{display:inline-flex;align-items:center;gap:8px;padding:8px 13px 8px 9px;border-radius:999px;text-decoration:none;color:#fff;font-weight:700;font-size:14px;background:rgba(8,8,10,.6);backdrop-filter:blur(6px);border:1px solid rgba(255,255,255,.18)}}
.back svg{{width:18px;height:18px}}
.collab{{font-family:var(--mono);font-size:9px;line-height:1.25;letter-spacing:.14em;text-transform:uppercase;text-align:center;padding:5px 8px;border-radius:8px;border:1px solid rgba(255,255,255,.22);background:rgba(8,8,10,.6);backdrop-filter:blur(6px)}}
.id{{position:relative;z-index:1;margin-top:-118px;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;padding:0 16px}}
.wordmark{{position:relative;margin:0;font-weight:900;font-style:italic;font-size:clamp(48px,15vw,68px);line-height:.9;letter-spacing:-.02em;text-transform:uppercase}}
.wm{{position:relative;display:block;background:linear-gradient(180deg,#fff 0%,#ffe9d1 45%,#ffa64d 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 3px 0 #000) drop-shadow(0 0 18px rgba(255,140,0,.6))}}
.wm-shadow{{position:absolute;inset:0;transform:translate(5px,5px);color:transparent;-webkit-text-stroke:1.5px var(--or);opacity:.85}}
.id h1{{margin:6px 0 0;font-weight:900;font-style:italic;text-transform:uppercase;font-size:clamp(30px,9.5vw,50px);line-height:.95;text-shadow:0 3px 0 #000,0 0 18px rgba(255,140,0,.5);text-wrap:balance}}
.id h1::after{{content:"";display:block;height:3px;width:46%;margin:12px auto 0;border-radius:3px;background:linear-gradient(90deg,transparent,var(--or),transparent);box-shadow:0 0 12px var(--or)}}
.id p{{margin:4px 0 0;max-width:40ch;color:var(--muted);font-size:14px;text-wrap:balance}}
h2{{font-weight:700;font-size:12px;letter-spacing:.2em;text-transform:uppercase;margin:0;color:#ffe0bf;display:flex;align-items:center;gap:10px}}
h2::after{{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--line),transparent)}}
h2 i{{width:8px;height:8px;border:1.5px solid var(--or);transform:rotate(45deg);box-shadow:0 0 8px var(--or)}}
section{{display:flex;flex-direction:column;gap:12px}}
/* Grosse bulle tuto */
.tuto{{position:relative;display:flex;align-items:stretch;min-height:190px;border-radius:22px;overflow:hidden;text-decoration:none;color:#16080b;
  background:radial-gradient(60% 80% at 100% 100%,rgba(255,140,0,.28),transparent 70%),radial-gradient(rgba(232,80,26,.12) 1px,transparent 1.4px) 0 0/14px 14px,#fbf7f4;
  border:1px solid #fff;box-shadow:0 0 0 6px rgba(255,140,0,.10),0 16px 34px rgba(0,0,0,.5);transition:transform .25s,box-shadow .25s}}
.tuto:hover,.tuto:focus-visible{{transform:translateY(-3px);box-shadow:0 0 0 6px rgba(255,140,0,.18),0 0 30px rgba(255,140,0,.4);outline:none}}
.tuto::after{{content:"";position:absolute;inset:7px;border-radius:16px;border:1px dashed rgba(232,80,26,.3);pointer-events:none}}
.tuto-txt{{position:relative;z-index:1;flex:1;min-width:0;max-width:60%;padding:22px 0 22px 20px;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:14px}}
.tuto-txt small{{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;color:#c25a00}}
.tuto-txt b{{font-weight:900;font-style:italic;text-transform:uppercase;font-size:30px;line-height:.98;text-wrap:balance}}
.tuto-txt b em{{font-style:inherit;color:var(--or2)}}
.tuto-btn{{display:inline-flex;align-items:center;gap:8px;padding:11px 15px;border-radius:12px;color:#fff;font-weight:900;font-size:15px;background:linear-gradient(120deg,#ff8c00,var(--or2));box-shadow:0 6px 18px rgba(255,120,0,.45);animation:ring 2.4s ease-out infinite}}
@keyframes ring{{0%{{box-shadow:0 0 0 0 rgba(255,140,0,.55)}}70%,100%{{box-shadow:0 0 0 11px rgba(255,140,0,0)}}}}
.tuto-btn svg{{width:15px;height:15px}}
.tuto-img{{position:absolute;right:0;bottom:0;height:96%;max-width:48%;object-fit:contain;object-position:bottom right;filter:drop-shadow(0 6px 14px rgba(0,0,0,.25));animation:sway 4s ease-in-out infinite;transform-origin:bottom center}}
@keyframes sway{{0%,100%{{transform:rotate(0) translateY(0)}}30%{{transform:rotate(-1.6deg) translateY(-3px)}}65%{{transform:rotate(1.2deg) translateY(-1px)}}}}
@media (max-width:359px){{.tuto-txt b{{font-size:24px}}}}
/* Rappel inscription -40 % */
.deal{{position:relative;display:flex;align-items:center;gap:14px;padding:14px 16px;border-radius:18px;text-decoration:none;color:#fff;overflow:hidden;
  background:radial-gradient(90% 70% at 85% 10%,#ffb04a 0%,transparent 60%),linear-gradient(160deg,#ff8c00,#c2280c);border:1px solid rgba(255,255,255,.2);box-shadow:0 14px 30px rgba(0,0,0,.45);transition:transform .25s}}
.deal:hover,.deal:focus-visible{{transform:translateY(-2px);outline:none}}
.deal-pct{{flex:none;display:grid;place-items:center;width:84px;height:84px;border-radius:16px;background:#fff6ec;color:#d84a10;font-weight:900;font-size:28px;letter-spacing:-.02em;transform:rotate(-4deg);box-shadow:0 8px 16px rgba(0,0,0,.25)}}
.deal-txt{{display:flex;flex-direction:column;gap:4px;min-width:0}}
.deal-txt small{{font-family:var(--mono);font-size:10px;letter-spacing:.16em;text-transform:uppercase;opacity:.9}}
.deal-txt b{{font-size:17px;font-weight:900;line-height:1.2}}
.deal-txt span{{font-size:13px;opacity:.92}}
.deal-go{{display:inline-flex;align-items:center;gap:6px;margin-top:4px;align-self:flex-start;padding:8px 12px;border-radius:10px;background:#fff;color:#14070a;font-weight:900;font-size:13px}}
.deal-go svg{{width:14px;height:14px}}
.warn{{display:flex;gap:10px;align-items:flex-start;margin:0;padding:10px 12px;border-radius:12px;font-size:12.5px;color:#e4dcd3;background:rgba(255,140,0,.07);border:1px dashed rgba(255,140,0,.45)}}
.warn i{{flex:none;font-style:normal}}
/* Grille produits */
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
.fmt-sep{{grid-column:1/-1;display:flex;flex-direction:column;align-items:center;gap:4px;margin:12px 0 2px;text-align:center}}
.fmt-sep b{{display:flex;align-items:center;gap:10px;width:100%;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#ffe0bf}}
.fmt-sep b::before,.fmt-sep b::after{{content:"";flex:1;height:1px;background:linear-gradient(90deg,transparent,rgba(255,170,90,.55))}}
.fmt-sep b::after{{background:linear-gradient(90deg,rgba(255,170,90,.55),transparent)}}
.fmt-sep span{{font-size:12.5px;color:#a9a39a;text-wrap:balance}}
@media (min-width:640px){{.grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media (min-width:860px){{.grid{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}
.prod{{display:flex;flex-direction:column;border-radius:16px;overflow:hidden;text-decoration:none;color:var(--fg);background:var(--card);border:1px solid var(--line);
  transition:transform .25s,border-color .25s,box-shadow .25s;animation:rise .6s cubic-bezier(.16,.8,.2,1) calc(.05s * var(--i)) both}}
@keyframes rise{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
.prod:hover,.prod:focus-visible{{transform:translateY(-3px);border-color:rgba(255,140,0,.7);box-shadow:0 0 20px rgba(255,140,0,.25);outline:none}}
.prod-img{{position:relative;display:block;background:#151b1b}}
.multi{{position:absolute;z-index:1;top:8px;right:8px;padding:5px 10px;border-radius:999px;font-weight:900;font-size:12.5px;letter-spacing:.02em;color:#fff;
  background:linear-gradient(120deg,#ff8c00,#ff4d1f);box-shadow:0 4px 12px rgba(0,0,0,.4);border:1px solid rgba(255,255,255,.35)}}
.prod-img img{{display:block;width:100%;height:auto}}
.prod-body{{display:flex;flex-direction:column;gap:6px;padding:10px 10px 12px}}
.prod-body b{{font-size:14px;line-height:1.2}}
.prod-body small{{font-size:11.5px;color:var(--muted);margin-top:-3px}}
.prices{{display:grid;grid-template-columns:1fr 1fr;gap:6px}}
.prices>span{{display:flex;flex-direction:column;align-items:flex-start;padding:6px 8px;border-radius:10px;font-weight:900;font-size:15px;line-height:1.1;white-space:nowrap}}
.prices i{{font-style:normal;font-family:var(--mono);font-size:9px;font-weight:500;letter-spacing:.1em;text-transform:uppercase;margin-bottom:2px}}
.buy{{background:rgba(255,255,255,.06);border:1px solid var(--line)}}.buy i{{color:var(--muted)}}
.sell{{color:#1a0b02;background:linear-gradient(160deg,#ffb04a,#ff8c00)}}.sell i{{color:#5a2d05}}
.go{{display:flex;align-items:center;gap:6px;font-size:12px;font-weight:700;color:#ffb366}}
.go svg{{width:13px;height:13px;transition:transform .2s}}.prod:hover .go svg{{transform:translateX(3px)}}
@media (max-width:359px){{.prices>span{{font-size:13px;padding:5px 6px}}}}
.foot-note{{margin:0;font-size:11.5px;color:var(--muted);text-align:center;text-wrap:balance}}
footer{{text-align:center;color:var(--muted);font-size:11px;font-family:var(--mono);letter-spacing:.12em;text-transform:uppercase}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}
</style>
<script defer src="https://cloud.umami.is/script.js" data-website-id="0dbabc26-fbaa-4648-9d36-1cbf47fa7976" data-tag="honneyclarck"></script>
</head>
<body>
<div class="sky" aria-hidden="true"></div>
<div class="wrap">
  <p class="open-tip"><span class="ot-ico" aria-hidden="true">⋮</span><span>Les liens ne s'ouvrent pas ? Touche <b>⋮</b> en haut à droite, puis <b>« Ouvrir dans le navigateur »</b>.</span></p>

  <header class="hero">
    <div class="banner" role="img" aria-label="Voiture de nuit devant un garage"></div>
    <div class="hero-top" style="justify-content:flex-end">
      <span class="collab">Collaboration<br>commerciale</span>
    </div>
    <div class="id">
      <div class="wordmark" aria-hidden="true"><span class="wm-shadow">Clark</span><span class="wm">Clark</span></div>
      <h1>Mes produits &amp; fournisseurs</h1>
      <p>Ce que j'achète en Chine et que je revends sur Vinted, avec la preuve de chaque vente. Touche un produit pour voir où je l'achète.</p>
    </div>
  </header>

  <section>
    <a class="tuto" href="{TUTO}" target="_blank" rel="noopener" data-umami-event="Tuto (produits)">
      <span class="tuto-txt">
        <small>Commence par ça</small>
        <b>Comment commander<em>&nbsp;?</em></b>
        <span class="tuto-btn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>Voir le tuto</span>
      </span>
      <img decoding="async" class="tuto-img" src="assets/sensei-tuto.webp" alt="" width="340" height="439">
    </a>

    <a class="deal" href="{BOON}" target="_blank" rel="noopener" data-umami-event="Inscription (produits)">
      <span class="deal-pct">-40%</span>
      <span class="deal-txt">
        <small>N'oublie pas</small>
        <b>Inscris-toi avec mon lien avant de commander</b>
        <span>Tu gagnes un coupon -40 %, ça aide beaucoup.</span>
        <span class="deal-go">M'inscrire{ARROW}</span>
      </span>
    </a>

    <p class="warn"><i aria-hidden="true">⚠️</i><span>L'agent n'est qu'un intermédiaire : vérifie toujours le vendeur, les photos de contrôle et l'authenticité des articles avant d'acheter et de revendre.</span></p>
  </section>

  <section>
    <h2><i></i>Mes produits vendus · {len({q[1] for q in P})}</h2>
    <div class="grid">
{chr(10).join(cards)}
    </div>
    <p class="foot-note">Prix d'achat hors frais de livraison. Prix de revente : mes ventes Vinted, pas une garantie.</p>
  </section>

  <footer>© 2026 Clark</footer>
</div>
<script src="assets/ouvrir.js?v=7"></script>
</body>
</html>
'''
open('produits.html','w',encoding='utf-8').write(page)
# Redirections Cloudflare (_redirects) : les liens Boonbuy passent par clarck-in-china.com/go/…
# TikTok bloque m.boonbuy.com dans son navigateur intégré, mais accepte notre domaine qui redirige côté serveur.
red=['# Généré par outils/generer_produits.py — redirections vers Boonbuy (302)',f'/go/inscription {BOON} 302']
red+=[f'/go/p{i:02d} {u} 302' for i,(n,u,a,v,note) in enumerate(P,1)]
open('_redirects','w',encoding='utf-8').write('\n'.join(red)+'\n');print('produits.html',len(P),'produits')
# Adresses des images versionnées (?v=empreinte) : une image remplacée se recharge tout de suite chez les visiteurs
import subprocess,sys;subprocess.run([sys.executable,'outils/versionner.py'],check=True)
