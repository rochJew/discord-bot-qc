/* Liens dans les navigateurs intégrés (TikTok, Instagram, Facebook, Snapchat).
   Comme sur Beacons : les liens gardent leur ouverture normale en nouvelle fenêtre (target="_blank"),
   sans interception ni fenêtre d'aide. On marque seulement la page (classe « in-app ») pour le style. */
(function(){
  if(/musical_ly|Bytedance|TikTok|Instagram|FBAN|FBAV|Snapchat/i.test(navigator.userAgent))document.documentElement.classList.add('in-app');
})();
