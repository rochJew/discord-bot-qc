# Génère produits.html à partir de la liste P (nom, lien Boonbuy, prix achat, prix revente, note).
# Photos : assets/produits/pNN.webp (480x600, recadrées depuis les captures Vinted du Google Doc).
# Usage : python3 outils/generer_produits.py (depuis la racine du dépôt)
import html
E=html.escape
TUTO='https://vm.tiktok.com/ZGd47oqVL/'
BOON='https://m.boonbuy.com/pages/register/index?inviteCode=44O1KTNNK'
# (nom, lien fournisseur Boonbuy, prix d'achat, prix de revente Vinted, note)
P=[("Peluche canette","https://boonbuy.cc/gXW5nOcd","2 €","16 à 22 €","Vendue 3 fois"),
 ("Montre squelette rouge","https://boonbuy.cc/UnxWnQ78","5 €","20 €",""),
 ("Tapis chat","https://boonbuy.cc/Dz1Jq7xS","1 €","29 €",""),
 ("Montre style Casio","https://boonbuy.cc/OFbr9EeY","1 €","10,99 €",""),
 ("Tapis vinyle","https://boonbuy.cc/6TXhVUyW","2 €","17 €",""),
 ("Tapis de bureau japonais","https://boonbuy.cc/rSuRVUot","1 €","15 €",""),
 ("Tapis billet","https://boonbuy.cc/hsN2ZuPN","1 €","18 €",""),
 ("Chapka à lunettes","https://boonbuy.cc/0STU6I5H","4 €","41 €",""),
 ("Montre Japan Style","https://boonbuy.cc/NgFRj7ii","5 €","59,99 €",""),
 ("Tapis de souris XXL manga","https://boonbuy.cc/TP3hV4Wl","1 €","22,50 €",""),
 ("Ceinture « La Cène »","https://boonbuy.cc/YC8BZdM2","1 €","10 €",""),
 ("Veste zippée réversible","https://boonbuy.cc/6AsSoQm3","8 €","27 €",""),
 ("Sweat col polo","https://boonbuy.cc/2ZeogplC","15 €","40 €",""),
 ("Hoodie zippé California","https://boonbuy.cc/lUTzRzJN","6 €","40 €",""),
 ("Ceinture boucle chromée","https://boonbuy.cc/We2JoYxy","1 €","9 €","")]
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>'
cards=[]
for i,(n,u,a,v,note) in enumerate(P,1):
    cards.append(f'''      <a class="prod" style="--i:{i}" href="{u}" target="_blank" rel="noopener" data-umami-event="Produit : {E(n)}">
        <span class="prod-img"><img src="assets/produits/p{i:02d}.webp" alt="{E(n)}" width="480" height="600" loading="{'eager' if i<=4 else 'lazy'}"><span class="sold">✓ Vendu sur Vinted</span></span>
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
<meta name="description" content="Les produits que j'achète en Chine via Boonbuy et revends sur Vinted, avec les liens des fournisseurs.">
<title>Clark — Mes produits</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;900&family=IBM+Plex+Mono:wght@500&display=swap">
<style>
/* Page produits HonneyClarck : même identité que le site, thème orange Boonbuy */
:root{{--night:#0b0a0c;--card:rgba(22,20,24,.82);--line:#33291f;--fg:#f6efe6;--muted:#a69d93;--or:#ff8c00;--or2:#c25a00;
  --display:"Rubik",system-ui,sans-serif;--mono:"IBM Plex Mono",ui-monospace,monospace;color-scheme:dark}}
*{{box-sizing:border-box}}html,body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}
body{{background:var(--night);color:var(--fg);font-family:var(--display);font-size:15px;line-height:1.45;min-height:100%;overflow-x:hidden;
  padding:env(safe-area-inset-top,0px) max(16px,env(safe-area-inset-right,0px)) calc(48px + env(safe-area-inset-bottom,0px)) max(16px,env(safe-area-inset-left,0px))}}
.sky{{position:fixed;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(70% 40% at 50% 100%,rgba(210,100,0,.22),transparent 70%),radial-gradient(50% 35% at 100% 10%,rgba(255,140,0,.10),transparent 70%),linear-gradient(180deg,#120e0b 0%,var(--night) 45%,#140d08 100%)}}
.wrap{{max-width:920px;margin:0 auto;display:flex;flex-direction:column;gap:24px}}
.open-tip{{display:flex;align-items:center;gap:10px;margin:10px 0 0;padding:9px 12px;border-radius:12px;font-size:12.5px;line-height:1.35;background:rgba(22,20,24,.92);border:1px solid var(--or);box-shadow:0 0 0 3px rgba(255,140,0,.15)}}
.open-tip b{{color:#fff;white-space:nowrap}}
.ot-ico{{flex:none;width:26px;height:26px;border-radius:8px;display:grid;place-items:center;font-size:18px;font-weight:900;color:#fff;background:var(--or)}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:10px}}
.back{{display:inline-flex;align-items:center;gap:8px;padding:9px 14px 9px 10px;border-radius:999px;text-decoration:none;color:#fff;font-weight:700;font-size:14px;background:var(--card);border:1px solid var(--line)}}
.back svg{{width:18px;height:18px}}
.collab{{font-family:var(--mono);font-size:9px;line-height:1.25;letter-spacing:.14em;text-transform:uppercase;text-align:center;padding:5px 8px;border-radius:8px;border:1px solid rgba(255,255,255,.22);background:rgba(8,8,10,.6)}}
.head{{text-align:center;display:flex;flex-direction:column;align-items:center;gap:8px}}
.head small{{font-family:var(--mono);font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:#ffb366}}
.head h1{{margin:0;font-weight:900;font-style:italic;text-transform:uppercase;font-size:clamp(30px,9vw,46px);line-height:.95;text-shadow:0 3px 0 #000,0 0 18px rgba(255,140,0,.5);text-wrap:balance}}
.head h1::after{{content:"";display:block;height:3px;width:46%;margin:12px auto 0;border-radius:3px;background:linear-gradient(90deg,transparent,var(--or),transparent);box-shadow:0 0 12px var(--or)}}
.head p{{margin:0;max-width:40ch;color:var(--muted);font-size:14px}}
h2{{font-weight:700;font-size:12px;letter-spacing:.2em;text-transform:uppercase;margin:0;color:#ffe0bf;display:flex;align-items:center;gap:10px}}
h2::after{{content:"";flex:1;height:1px;background:linear-gradient(90deg,var(--line),transparent)}}
h2 i{{width:8px;height:8px;border:1.5px solid var(--or);transform:rotate(45deg);box-shadow:0 0 8px var(--or)}}
section{{display:flex;flex-direction:column;gap:12px}}
/* Bloc « comment commander » */
.how{{position:relative;display:flex;flex-direction:column;gap:12px;padding:16px;border-radius:18px;background:radial-gradient(110% 80% at 100% 0%,rgba(255,140,0,.2),transparent 60%),var(--card);border:1px solid rgba(255,140,0,.5)}}
.tuto-btn{{display:flex;align-items:center;justify-content:center;gap:9px;padding:13px;border-radius:12px;text-decoration:none;color:#fff;font-weight:900;font-size:15px;
  background:linear-gradient(120deg,#ff8c00,#e8501a);box-shadow:0 6px 18px rgba(255,120,0,.4);animation:ring 2.4s ease-out infinite}}
@keyframes ring{{0%{{box-shadow:0 0 0 0 rgba(255,140,0,.5)}}70%,100%{{box-shadow:0 0 0 10px rgba(255,140,0,0)}}}}
.tuto-btn svg{{width:16px;height:16px}}
.steps{{margin:0;padding:0;list-style:none;counter-reset:s;display:flex;flex-direction:column;gap:8px}}
.steps li{{counter-increment:s;display:flex;align-items:flex-start;gap:10px;font-size:13.5px;color:#e4dcd3}}
.steps li::before{{content:counter(s);flex:none;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-family:var(--mono);font-size:11px;color:#fff;background:linear-gradient(160deg,#ffa133,#b85400)}}
.steps b{{color:#fff}}
.signup{{align-self:flex-start;display:inline-flex;align-items:center;gap:7px;padding:10px 14px;border-radius:10px;background:#fff;color:#14070a;font-weight:900;font-size:14px;text-decoration:none}}
.signup svg{{width:15px;height:15px}}
.warn{{margin:0;font-size:12px;color:var(--muted)}}
/* Grille produits */
.grid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}
@media (min-width:640px){{.grid{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media (min-width:860px){{.grid{{grid-template-columns:repeat(4,minmax(0,1fr))}}}}
.prod{{display:flex;flex-direction:column;border-radius:16px;overflow:hidden;text-decoration:none;color:var(--fg);background:var(--card);border:1px solid var(--line);
  transition:transform .25s,border-color .25s,box-shadow .25s;animation:rise .6s cubic-bezier(.16,.8,.2,1) calc(.05s * var(--i)) both}}
@keyframes rise{{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:none}}}}
.prod:hover,.prod:focus-visible{{transform:translateY(-3px);border-color:rgba(255,140,0,.7);box-shadow:0 0 20px rgba(255,140,0,.25);outline:none}}
.prod-img{{position:relative;display:block;aspect-ratio:4/5;background:#1a1612}}
.prod-img img{{display:block;width:100%;height:100%;object-fit:cover}}
.sold{{position:absolute;left:8px;bottom:8px;font-size:10.5px;font-weight:700;padding:4px 8px;border-radius:999px;color:#fff;background:rgba(9,177,119,.92)}}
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
  <nav class="top">
    <a class="back" id="back" href="index.html?utm_content=honneyclarck" data-umami-event="Retour (produits)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6"/></svg>Retour</a>
    <span class="collab">Collaboration<br>commerciale</span>
  </nav>

  <header class="head">
    <small>HonneyClarck · Achat-revente</small>
    <h1>Mes produits &amp; fournisseurs</h1>
    <p>Ce que j'achète en Chine via Boonbuy et que je revends sur Vinted. Touche un produit pour ouvrir son fournisseur.</p>
  </header>

  <section>
    <h2><i></i>Comment commander sur mes fournisseurs</h2>
    <div class="how">
      <a class="tuto-btn" href="{TUTO}" target="_blank" rel="noopener" data-umami-event="Tuto Boonbuy (produits)"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>Voir le tuto Boonbuy</a>
      <ol class="steps">
        <li><span><b>Inscris-toi</b> sur Boonbuy avec mon lien : coupon -40 %</span></li>
        <li><span><b>Ouvre un produit</b> ci-dessous et ajoute-le au panier</span></li>
        <li><span><b>Vérifie les photos</b> de contrôle qualité à l'entrepôt</span></li>
        <li><span><b>Fais-toi livrer</b> en regroupant plusieurs articles (moins cher)</span></li>
      </ol>
      <a class="signup" href="{BOON}" target="_blank" rel="noopener" data-umami-event="Inscription Boonbuy (produits)">S'inscrire avec mon lien{ARROW}</a>
      <p class="warn">Boonbuy n'est qu'un intermédiaire : vérifie toujours le vendeur et l'authenticité des articles avant d'acheter et de revendre.</p>
    </div>
  </section>

  <section>
    <h2><i></i>Mes produits vendus · {len(P)}</h2>
    <div class="grid">
{chr(10).join(cards)}
    </div>
    <p class="foot-note">Prix d'achat hors frais de livraison. Prix de revente : mes ventes Vinted, pas une garantie.</p>
  </section>

  <footer>© 2026 Clark</footer>
</div>
<script>
(function(){{
  var b=document.getElementById('back');
  b.addEventListener('click',function(e){{try{{if(document.referrer&&new URL(document.referrer).origin===location.origin&&history.length>1){{e.preventDefault();history.back()}}}}catch(err){{}}}});
  if(/musical_ly|Bytedance|TikTok|Instagram|FBAN|FBAV|Snapchat/i.test(navigator.userAgent)){{document.querySelectorAll('a[target="_blank"]').forEach(function(a){{a.removeAttribute('target')}})}}
}})();
</script>
</body>
</html>
'''
open('produits.html','w',encoding='utf-8').write(page);print('produits.html',len(P),'produits')
