// Catalogue : chargé depuis assets/catalogue.json (généré par outils/generer_catalogue.py)
(function(){
  var sec=document.getElementById('catalogue');if(!sec)return;
  var chips=sec.querySelector('.cat-chips'),grid=sec.querySelector('.cat-grid'),more=sec.querySelector('.cat-more');
  var NOMS={'👕 Vetement':'👕 Vêtements','🧥 Veste':'🧥 Vestes','🪩 tenue soirée':'🪩 Tenues de soirée','⌚️ Accessoires':'⌚️ Accessoires','👟Chaussures':'👟 Chaussures'};
  var tout=[],liste=[],vus=0,PAS=12;
  function esc(t){return String(t).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function carte(a){
    var prix=a.prix?esc(a.prix)+' €':'';
    return '<div class="cat-card"><a class="cat-main" href="'+esc(a.lien)+'" target="_blank" rel="noopener" data-umami-event="Catalogue : '+esc(a.nom)+'">'+
      '<span class="cat-img">'+(a.img?'<img src="'+esc(a.img)+'" alt="'+esc(a.nom)+'" loading="lazy" width="480" height="600">':'')+(prix?'<span class="cat-price">'+prix+'</span>':'')+'</span>'+
      '<span class="cat-body"><b>'+esc(a.nom)+'</b><span class="cat-go">Voir sur Boonbuy →</span></span></a>'+
      (a.tiktok?'<a class="cat-tt" href="'+esc(a.tiktok)+'" target="_blank" rel="noopener" data-umami-event="Catalogue vidéo : '+esc(a.nom)+'">▶ Voir la vidéo</a>':'')+'</div>';
  }
  function afficher(){var html='';var fin=Math.min(liste.length,vus+PAS);for(var i=vus;i<fin;i++)html+=carte(liste[i]);grid.insertAdjacentHTML('beforeend',html);vus=fin;more.hidden=vus>=liste.length}
  function filtrer(cat){liste=cat?tout.filter(function(a){return a.cat===cat}):tout;grid.innerHTML='';vus=0;afficher();
    chips.querySelectorAll('.cat-chip').forEach(function(c){c.setAttribute('aria-selected',String((c.getAttribute('data-cat')||'')===(cat||'')))})}
  more.addEventListener('click',afficher);
  fetch('assets/catalogue.json').then(function(r){return r.json()}).then(function(d){
    tout=d;var cats=[];d.forEach(function(a){if(a.cat&&cats.indexOf(a.cat)<0)cats.push(a.cat)});
    chips.innerHTML='<button class="cat-chip" type="button" role="tab" data-cat="">Tout ('+d.length+')</button>'+cats.map(function(c){
      var n=d.filter(function(a){return a.cat===c}).length;return '<button class="cat-chip" type="button" role="tab" data-cat="'+esc(c)+'">'+esc(NOMS[c]||c)+' ('+n+')</button>'}).join('');
    chips.addEventListener('click',function(e){var b=e.target.closest('.cat-chip');if(b)filtrer(b.getAttribute('data-cat')||'')});
    filtrer('');
  }).catch(function(){sec.hidden=true});
})();
