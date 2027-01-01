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
  // Certains catalogues (BFEM et CFEE) possèdent déjà une vraie barre ARIA.
  // Garder les autres modèles inchangés ; adopter le même contrat pour les quatre onglets.
  var accessible=null,dernier=null;
  function lier(bar,b){
    if(bar.getAttribute('role')!=='tablist')return null;
    var boutons=Array.from(bar.querySelectorAll('button')),natifs=boutons.filter(function(x){return x!==b});
    var panels=Array.from(bar.parentNode.children).filter(function(x){return x.matches('.panel[data-p]')});
    var p=natifs.map(function(x){return panels.find(function(y){return y.dataset.p===x.dataset.t})});
    if(!natifs.length||natifs.some(function(x){return x.getAttribute('role')!=='tab'||!x.dataset.t})||p.some(function(x){return !x})||new Set(p).size!==p.length)return null;
    p.push(panneau);
    if(!bar.hasAttribute('aria-label')&&!bar.hasAttribute('aria-labelledby'))bar.setAttribute('aria-label','Ressources de la matière');
    if(!panneau.id)panneau.id='st-panel-statistiques';
    panneau.hidden=true;bar.after(panneau);
    boutons.forEach(function(x,i){
      var y=p[i];
      if(!x.id)x.id='st-tab-'+i;
      if(!y.id)y.id='st-panel-'+i;
      x.setAttribute('role','tab');x.removeAttribute('aria-pressed');x.setAttribute('aria-controls',y.id);
      y.setAttribute('role','tabpanel');y.removeAttribute('aria-label');y.setAttribute('aria-labelledby',x.id);y.tabIndex=0;
    });
    var a={bar:bar,boutons:boutons,panels:p};
    dernier=natifs.find(function(x){return x.classList.contains('on')})||natifs[0];
    selection(a,dernier);
    bar.addEventListener('keydown',function(e){
      var c=e.target.closest('[role="tab"]'),i=boutons.indexOf(c),j;
      if(i<0||e.altKey||e.ctrlKey||e.metaKey||e.shiftKey)return;
      if(e.key==='ArrowRight')j=(i+1)%boutons.length;
      else if(e.key==='ArrowLeft')j=(i+boutons.length-1)%boutons.length;
      else if(e.key==='Home')j=0;else if(e.key==='End')j=boutons.length-1;else return;
      e.preventDefault();boutons[j].click();boutons[j].focus();
    });
    return a;
  }
  function selection(a,c){
    a.boutons.forEach(function(x,i){
      var ici=x===c;
      x.classList.toggle('on',ici);x.setAttribute('aria-selected',String(ici));x.tabIndex=ici?0:-1;
      a.panels[i].hidden=!ici;
    });
  }
  function quitter(){
    actif=false;document.documentElement.classList.remove('st-mode');
    if(accessible){panneau.hidden=true;selection(accessible,dernier);return;}
    panneau.remove();
    var b=main.querySelector('.st-onglet');if(b){b.classList.remove('on');b.setAttribute('aria-pressed','false')}
  }
  function ouvrir(){
    var bar=barre();if(!bar)return;
    actif=true;document.documentElement.classList.add('st-mode');bar.after(panneau);
    if(accessible&&accessible.bar===bar){selection(accessible,bar.querySelector('.st-onglet'));return;}
    bar.querySelectorAll('button').forEach(function(b){var ici=b.classList.contains('st-onglet');b.classList.toggle('on',ici);b.setAttribute('aria-pressed',String(ici))});
  }
  function poser(){
    var bar=barre();
    if(bar&&!bar.querySelector('.st-onglet')){
      var modele=bar.querySelectorAll('button'),b=document.createElement('button');modele=modele[modele.length-1];
      b.type='button';b.className=(modele?modele.className:'tab').replace(/\b(on|t-[a-z]+)\b/g,'').trim()+' st-onglet';
      b.textContent='📊 Statistiques';b.setAttribute('aria-pressed','false');
      bar.classList.add('st-bar');bar.appendChild(b);
      accessible=lier(bar,b);
      bar.addEventListener('click',function(e){
        var c=e.target.closest('button');if(!c||!bar.contains(c))return;
        if(c.classList.contains('st-onglet')){e.stopImmediatePropagation();ouvrir()}
        else {if(actif)quitter();if(accessible&&accessible.bar===bar&&accessible.boutons.indexOf(c)>=0){dernier=c;selection(accessible,c);}}
      },true);
    }
    if(actif&&!panneau.isConnected)quitter();
    if(accessible&&accessible.bar===bar&&!panneau.isConnected){panneau.hidden=true;bar.after(panneau);}
  }
  poser();
  new MutationObserver(poser).observe(main,{childList:true,subtree:true});
  function adresse(){if(location.hash==='#statistiques')ouvrir()}
  adresse();addEventListener('hashchange',adresse);
})();
