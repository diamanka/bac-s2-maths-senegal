/* Onglet « Statistiques » des pages de matière. Contenu : <template id="st-source">, posé par tools/generer-statistiques.py. */
(function(){
  var src=document.getElementById('st-source'),main=document.querySelector('main');
  if(!src||!main)return;
  if(!main.querySelector('#bt-ann,#pt-ann,.revision-tabs,.secs,.tabs>[data-t^="ann"]')&&document.querySelector('.revision-tabs'))main=document.body;
  var actif=false,panneau=document.createElement('section');
  panneau.className='st-panneau';panneau.setAttribute('aria-label','Statistiques');
  panneau.appendChild(src.content.cloneNode(true));
  panneau.addEventListener('click',function(e){
    var b=e.target.closest('[data-stf]');if(!b)return;
    panneau.querySelectorAll('[data-stf]').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
    panneau.querySelectorAll('[data-st]').forEach(function(x){x.hidden=x.dataset.st!==b.dataset.stf});
  });
  function barre(){
    var b=document.getElementById('bt-ann')||document.getElementById('pt-ann')||main.querySelector('.tabs>[data-t^="ann"]');
    return b?b.parentNode:main.querySelector('.revision-tabs,.secs');
  }
  function quitter(){
    actif=false;document.documentElement.classList.remove('st-mode');panneau.remove();
    var b=main.querySelector('.st-onglet');if(b){b.classList.remove('on');b.setAttribute('aria-pressed','false')}
  }
  function ouvrir(){
    var bar=barre();if(!bar)return;
    actif=true;document.documentElement.classList.add('st-mode');bar.after(panneau);
    bar.querySelectorAll('button').forEach(function(b){var ici=b.classList.contains('st-onglet');b.classList.toggle('on',ici);b.setAttribute('aria-pressed',String(ici))});
  }
  function poser(){
    var bar=barre();
    if(bar&&!bar.querySelector('.st-onglet')){
      var modele=bar.querySelectorAll('button'),b=document.createElement('button');modele=modele[modele.length-1];
      b.type='button';b.className=(modele?modele.className:'tab').replace(/\b(on|t-[a-z]+)\b/g,'').trim()+' st-onglet';
      b.textContent='📊 Statistiques';b.setAttribute('aria-pressed','false');
      bar.classList.add('st-bar');bar.appendChild(b);
      bar.addEventListener('click',function(e){
        var c=e.target.closest('button');if(!c||!bar.contains(c))return;
        if(c.classList.contains('st-onglet')){e.stopImmediatePropagation();ouvrir()}else if(actif)quitter();
      },true);
    }
    if(actif&&!panneau.isConnected)quitter();
  }
  poser();
  new MutationObserver(poser).observe(main,{childList:true,subtree:true});
  function adresse(){if(location.hash==='#statistiques')ouvrir()}
  adresse();addEventListener('hashchange',adresse);
})();
