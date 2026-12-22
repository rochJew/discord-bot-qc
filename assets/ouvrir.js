/* Liens dans les navigateurs intégrés (TikTok, Instagram, Facebook, Snapchat).
   Comme sur Beacons : le lien s'ouvre directement dans l'appli, sans demande « ouvrir dans le navigateur ».
   Ces navigateurs ignorent parfois les liens « nouvel onglet » (target=_blank) : on les ouvre donc dans le même onglet. */
(function(){
  if(!/musical_ly|Bytedance|TikTok|Instagram|FBAN|FBAV|Snapchat/i.test(navigator.userAgent))return;
  document.documentElement.classList.add('in-app');
  function direct(){document.querySelectorAll('a[target="_blank"]').forEach(function(a){a.removeAttribute('target')})}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',direct);else direct();
})();
