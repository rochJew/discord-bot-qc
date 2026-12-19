/* Ouverture directe des liens hors de TikTok / Instagram / Facebook / Snapchat.
   Dans ces navigateurs intégrés, un clic sur un lien externe essaie d'ouvrir le vrai navigateur :
   - Android : lien « intent » vers Chrome (sinon le navigateur par défaut) ;
   - iPhone  : lien « x-safari-https » vers Safari.
   Si l'appli bloque l'ouverture, le lien s'ouvre quand même dans l'appli après un court délai. */
(function(){
  var ua=navigator.userAgent;
  if(!/musical_ly|Bytedance|TikTok|Instagram|FBAN|FBAV|Snapchat/i.test(ua))return;
  document.documentElement.classList.add('in-app');
  var android=/Android/i.test(ua), ios=/iPhone|iPad|iPod/i.test(ua);
  function secours(url){var t=setTimeout(function(){if(!document.hidden)location.href=url},1500);
    document.addEventListener('visibilitychange',function(){if(document.hidden)clearTimeout(t)},{once:true});}
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
    var u;try{u=new URL(a.href,location.href)}catch(err){return}
    if(!/^https?:$/.test(u.protocol)||u.host===location.host)return;   // liens internes au site : normal
    e.preventDefault();
    var url=u.href;
    if(android){
      location.href='intent://'+url.replace(/^https?:\/\//,'')+'#Intent;scheme='+u.protocol.replace(':','')+';S.browser_fallback_url='+encodeURIComponent(url)+';end';
      secours(url);
    }else if(ios){
      location.href='x-safari-'+url;
      secours(url);
    }else{location.href=url}
  },false);
})();
