// Catalogue : chargé depuis assets/catalogue.json (généré par outils/generer_catalogue.py)
// Tout est affiché, rangé par rubriques ; les onglets filtrent par catégorie.
(function(){
  var sec=document.getElementById('catalogue');if(!sec)return;
  var chips=sec.querySelector('.cat-chips'),grid=sec.querySelector('.cat-grid');
  var tout=[];
  function esc(t){return String(t).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function carte(a){
    var prix=a.prix?esc(a.prix)+' €':'';
    return '<div class="cat-card"><a class="cat-main" href="'+esc(a.lien)+'" target="_blank" rel="noopener" data-umami-event="Catalogue : '+esc(a.nom)+'">'+
      '<span class="cat-img">'+(a.img?'<img decoding="async" src="'+esc(a.img)+'" alt="'+esc(a.nom)+'" loading="lazy" width="480" height="600">':'')+(prix?'<span class="cat-price">'+prix+'</span>':'')+'</span>'+
      '<span class="cat-body"><b>'+esc(a.nom)+'</b><span class="cat-go">Voir sur Boonbuy →</span></span></a>'+
      (a.tiktok?'<a class="cat-tt" href="'+esc(a.tiktok)+'" target="_blank" rel="noopener" data-umami-event="Catalogue vidéo : '+esc(a.nom)+'">▶ Voir la vidéo</a>':'')+'</div>';
  }
  function afficher(cat){
    var liste=cat?tout.filter(function(a){return a.cat===cat}):tout,groupes=[],g=null;
    liste.forEach(function(a){if(!g||g.nom!==a.rubrique){g={nom:a.rubrique,items:[]};groupes.push(g)}g.items.push(a)});
    grid.innerHTML=groupes.map(function(g){
      return '<div class="cat-sec"><h3>'+esc(g.nom)+'<span>'+g.items.length+'</span></h3><div class="cat-cards">'+g.items.map(carte).join('')+'</div></div>';
    }).join('');
    chips.querySelectorAll('.cat-chip').forEach(function(c){c.setAttribute('aria-selected',String((c.getAttribute('data-cat')||'')===(cat||'')))});
  }
  fetch('assets/catalogue.json').then(function(r){return r.json()}).then(function(d){
    tout=d;var cats=[];d.forEach(function(a){if(a.cat&&cats.indexOf(a.cat)<0)cats.push(a.cat)});
    chips.innerHTML='<button class="cat-chip" type="button" role="tab" data-cat="">Tout ('+d.length+')</button>'+cats.map(function(c){
      var n=d.filter(function(a){return a.cat===c}).length;return '<button class="cat-chip" type="button" role="tab" data-cat="'+esc(c)+'">'+esc(c)+' ('+n+')</button>'}).join('');
    chips.addEventListener('click',function(e){
      var b=e.target.closest('.cat-chip');if(!b)return;
      afficher(b.getAttribute('data-cat')||'');
      // si on était descendu dans la liste, on remonte au début du catalogue
      if(grid.getBoundingClientRect().top<0)grid.scrollIntoView({block:'start'});
    });
    afficher('');
  }).catch(function(){sec.hidden=true});
})();
