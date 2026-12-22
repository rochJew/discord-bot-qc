/* Liens dans les navigateurs intégrés (TikTok, Instagram, Facebook, Snapchat).
   - Liens normaux : ouverts dans la même page (ces navigateurs ignorent parfois les « nouvel onglet »).
   - TikTok bloque le site de Boonbuy (« TikTok ne peut pas ouvrir cette page directement »).
     Les liens marqués data-dest="…" (Boonbuy), dans TikTok :
     - Android : ouverture automatique dans Chrome (lien intent, méthode A validée sur téléphone) ;
     - partout : fenêtre d'aide en secours (bouton Chrome, « Copier le lien », étapes ⋯ → Ouvrir dans le navigateur). */
(function(){
  var ua=navigator.userAgent;
  if(!/musical_ly|Bytedance|TikTok|Instagram|FBAN|FBAV|Snapchat/i.test(ua))return;
  var tiktok=/musical_ly|Bytedance|TikTok/i.test(ua), android=/Android/i.test(ua);
  document.documentElement.classList.add('in-app');

  function prep(){
    document.querySelectorAll('a[target="_blank"]').forEach(function(a){
      // dans TikTok, les liens Boonbuy gardent target=_blank : Umami ne les suit pas, la fenêtre d'aide s'en charge
      if(!(tiktok&&a.hasAttribute('data-dest')))a.removeAttribute('target');
    });
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',prep);else prep();
  if(!tiktok)return;

  function suivre(nom){try{window.umami&&window.umami.track(nom)}catch(e){}}

  var css='.oo-back{position:fixed;inset:0;z-index:9999;display:flex;align-items:flex-end;justify-content:center;background:rgba(0,0,0,.6);backdrop-filter:blur(3px)}'+
  '.oo-back[hidden]{display:none}'+
  '.oo-sheet{position:relative;width:100%;max-width:460px;margin:0 10px 10px;padding:22px 18px 18px;border-radius:22px;background:#141218;color:#f6efe6;border:1px solid rgba(255,120,40,.55);'+
  'box-shadow:0 -10px 40px rgba(0,0,0,.6);font-family:Rubik,system-ui,sans-serif;text-align:center;animation:ooUp .28s cubic-bezier(.2,.8,.2,1)}'+
  '@keyframes ooUp{from{transform:translateY(40px);opacity:0}to{transform:none;opacity:1}}'+
  '.oo-x{position:absolute;top:10px;right:12px;width:34px;height:34px;border:0;border-radius:50%;background:rgba(255,255,255,.08);color:#fff;font-size:20px;line-height:1;cursor:pointer}'+
  '.oo-ico{width:52px;height:52px;margin:0 auto 10px;border-radius:16px;display:grid;place-items:center;font-size:26px;background:linear-gradient(160deg,#ff8c2e,#e8231f)}'+
  '.oo-sheet b.oo-t{display:block;font-size:19px;font-weight:900;line-height:1.2}'+
  '.oo-sheet p{margin:8px 0 0;font-size:13.5px;line-height:1.4;color:#cfc6bd}'+
  '.oo-btn{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;margin-top:14px;padding:14px;border:0;border-radius:14px;font:inherit;font-weight:900;font-size:16px;cursor:pointer}'+
  '.oo-main{color:#fff;background:linear-gradient(120deg,#ff8c2e,#e8231f);box-shadow:0 6px 18px rgba(255,90,40,.4)}'+
  '.oo-copy{color:#14070a;background:#fff}'+
  '.oo-copy.ok{background:#1f9d55;color:#fff}'+
  '.oo-steps{margin:16px 0 0;padding:12px 14px;list-style:none;counter-reset:s;text-align:left;border-radius:14px;background:rgba(255,255,255,.05);border:1px dashed rgba(255,120,40,.45)}'+
  '.oo-steps li{counter-increment:s;display:flex;align-items:center;gap:10px;font-size:14px;padding:3px 0}'+
  '.oo-steps li::before{content:counter(s);flex:none;width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-size:12px;font-weight:900;color:#fff;background:#ff6a2a}'+
  '.oo-steps b{color:#fff}'+
  '.oo-or{margin-top:12px;font-size:12px;color:#a69d93;text-transform:uppercase;letter-spacing:.12em}'+
  '.oo-url{margin-top:8px;font-size:11px;color:#8d857c;word-break:break-all}';

  var back,lien;
  function construire(){
    var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
    back=document.createElement('div');back.className='oo-back';back.hidden=true;
    back.innerHTML='<div class="oo-sheet" role="dialog" aria-modal="true" aria-labelledby="oo-t">'+
      '<button class="oo-x" type="button" aria-label="Fermer">×</button>'+
      '<div class="oo-ico" aria-hidden="true">🔓</div>'+
      (android?'<b class="oo-t" id="oo-t">Ouverture dans Chrome…</b><p>Si Chrome ne s\'ouvre pas, utilise une des solutions ci-dessous pour profiter du coupon <b>-40 %</b>.</p>'
              :'<b class="oo-t" id="oo-t">Ouvre ce lien dans ton navigateur</b><p>TikTok bloque ce site. Ouvre-le dans ton navigateur pour profiter du coupon <b>-40 %</b>.</p>')+
      (android?'<button class="oo-btn oo-main oo-chrome" type="button">Ouvrir dans Chrome</button><div class="oo-or">ou</div>':'')+
      '<ol class="oo-steps"><li><span>Touche <b>⋯</b> en haut à droite</span></li><li><span>Choisis <b>« Ouvrir dans le navigateur »</b></span></li><li><span>Retouche le lien sur mon site</span></li></ol>'+
      '<div class="oo-or">ou</div>'+
      '<button class="oo-btn oo-copy" type="button">Copier le lien</button>'+
      '<p>puis colle-le dans Chrome ou Safari</p>'+
      '<div class="oo-url"></div></div>';
    document.body.appendChild(back);
    back.addEventListener('click',function(e){if(e.target===back||e.target.closest('.oo-x'))back.hidden=true});
    var bc=back.querySelector('.oo-chrome');
    if(bc)bc.addEventListener('click',function(){suivre('TikTok : ouvrir dans Chrome (bouton)');chrome()});
    var cp=back.querySelector('.oo-copy');
    cp.addEventListener('click',function(){
      suivre('TikTok : copier le lien');
      function ok(){cp.classList.add('ok');cp.textContent='✓ Lien copié';setTimeout(function(){cp.classList.remove('ok');cp.textContent='Copier le lien'},2500)}
      function secours(){var t=document.createElement('textarea');t.value=lien;t.setAttribute('readonly','');t.style.cssText='position:fixed;opacity:0';document.body.appendChild(t);t.select();try{document.execCommand('copy')}catch(e){}document.body.removeChild(t);ok()}
      if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(lien).then(ok,secours);else secours();
    });
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[data-dest]');if(!a)return;
    e.preventDefault();
    if(!back)construire();
    lien=a.getAttribute('data-dest');
    back.querySelector('.oo-url').textContent=lien;
    back.hidden=false;
    suivre('TikTok : fenêtre lien bloqué');
    if(android){suivre('TikTok : ouverture auto Chrome');setTimeout(chrome,60)}
  },false);
  function chrome(){location.href='intent://'+lien.replace(/^https?:\/\//,'')+'#Intent;scheme=https;package=com.android.chrome;end'}
})();
