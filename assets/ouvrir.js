/* Liens dans les navigateurs intégrés (TikTok, Instagram, Facebook, Snapchat).
   On marque la page (classe « in-app ») pour le style.
   Dans TikTok seulement (il bloque Boonbuy) : un clic sur un lien Boonbuy passe par la page
   « 3 petits points » (ouvrir.html), qui explique comment ouvrir dans le navigateur ;
   une fois dans le navigateur, cette page renvoie direct sur l'article, code d'invitation compris.
   Ailleurs (Instagram, Safari, Chrome…), les liens Boonbuy s'ouvrent normalement. */
(function(){
  var ua=navigator.userAgent,html=document.documentElement;
  if(/musical_ly|Bytedance|TikTok|trill_|ByteLocale|Instagram|FBAN|FBAV|Snapchat/i.test(ua))html.classList.add('in-app');
  if(!/musical_ly|Bytedance|TikTok|trill_|ByteLocale/i.test(ua))return;
  html.classList.add('tiktok');
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');
    if(!a||!/(^|\.)boonbuy\.(com|cc)$/i.test(a.hostname))return;
    a.href='/ouvrir?u='+encodeURIComponent(a.href);
  },true);
})();
