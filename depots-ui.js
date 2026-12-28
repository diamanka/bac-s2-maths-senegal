/* Sujets déposés par l'administrateur : cartes ajoutées à leur place (année) dans la page. Données : tools/poser-depots.py. */
(function(){
  var src=document.getElementById('depots-source');if(!src)return;
  var concours=/\/concours\//.test(location.pathname);
  function annee(c){var b=c.dataset.y||(c.querySelector('b')||{}).textContent||'';return parseInt(b,10)||0}
  function filtre(){var b=document.querySelector('.ann-tabs button[aria-pressed="true"][data-g]');return b?b.dataset.g:'all'}
  function poser(){
    if(document.querySelector('.ann-card.depot'))return;
    var grille=document.querySelector('.ann-grid');if(!grille)return;
    if(concours){
      var s=document.createElement('section');s.className='ch ann-section';
      s.innerHTML='<h2>Ajouts récents</h2><div class="ann-grid"></div>';
      var sec=grille.closest('.ann-section')||grille;sec.parentNode.insertBefore(s,sec);grille=s.lastChild;
    }
    var g=filtre();
    [].slice.call(src.content.cloneNode(true).children).sort(function(a,b){return annee(b)-annee(a)}).forEach(function(c){
      var y=annee(c),avant=[].slice.call(grille.children).find(function(x){return x.matches('.ann-card')&&annee(x)<y});
      grille.insertBefore(c,avant||null);
      c.hidden=g!=='all'&&c.dataset.g!==g&&!(g==='r'&&/[34]/.test(c.dataset.g));
    });
  }
  poser();
  new MutationObserver(poser).observe(document.querySelector('main')||document.body,{childList:true,subtree:true});
})();
