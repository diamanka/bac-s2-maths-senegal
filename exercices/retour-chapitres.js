/* Bouton accueil partout, pas de bouton recherche sur les exercices (Ousmane 21/12). */
(function(){
  document.querySelectorAll('a.search-pill').forEach(function(a){a.remove();});
  if(!document.querySelector('a.home-pill')){
    var st=document.createElement('style');
    st.textContent='.nav-pills{position:fixed;right:14px;bottom:14px;z-index:60;display:flex;flex-direction:column;gap:8px;align-items:flex-end}.home-pill{display:inline-flex;align-items:center;gap:6px;background:#1b5fc4;color:#fff;text-decoration:none;font:600 .85rem system-ui,sans-serif;padding:9px 14px;border-radius:99px;box-shadow:0 4px 12px rgba(0,0,0,.18)}';
    document.head.appendChild(st);
    var span=document.createElement('span'); span.className='nav-pills';
    span.innerHTML='<a class="home-pill" href="../" aria-label="Retour à l’accueil">← Accueil</a>';
    document.body.appendChild(span);
  }
  document.querySelectorAll('nav.jump').forEach(function(n){n.remove();});
})();
/* Les fiches partagées renvoient à la page matière qui a ouvert l’exercice. */
(function(){
  var params=new URLSearchParams(location.search);
  var de=(params.get('de')||'').toLowerCase();
  var file=location.pathname.split('/').pop().replace(/\.html$/,'');
  var modern=document.querySelectorAll('a.retour-chapitres');
  var liens=modern.length?modern:document.querySelectorAll('a[href="../index.html"],a[href="./index.html"],a[href="index.html"]');
  if(!liens.length)return;
  var MATIERES=[[/^maths-(?:tc|s1|l1l2)-/,'maths'],[/^pc-(?:s2|l1l2)-/,'physique'],[/^svt-/,'svt'],
    [/^francais-/,'francais'],[/^philo-/,'philosophie'],[/^anglais-/,'anglais'],
    [/^(?:histoire|geo)-/,'histoire-geographie'],[/^economie-/,'economie'],
    [/^(allemand|espagnol|portugais|arabe|italien|russe)-/,'$1']];
  var matiere=modern.length?liens[0].dataset.matiere:'';
  for(var i=0;!matiere&&i<MATIERES.length;i++){
    var m=file.match(MATIERES[i][0]);
    if(m)matiere=MATIERES[i][1].replace('$1',m[1]||'');
  }
  var SERIES_RACINE=['s1','s2','l1','l2','la'];
  var SERIES_AUTRES=['s1a','s2a','s1a-s2a','s3','s4','s5','s4-s5','lar','steg','stidd','t1-t2','f6'];
  function connue(s){return SERIES_RACINE.includes(s)||SERIES_AUTRES.includes(s);}
  function discipline(s){return s==='f6'&&/^pc-s2-ch(?:09|10|11|12)$/.test(file)?'chimie':matiere;}
  function route(path){
    var m=path.match(/^(?:(annales-par-serie)\/([a-z0-9-]+)|(la\/l-ar)|([a-z0-9-]+))\/([a-z0-9-]+)\/index\.html$/);
    if(!m)return '';
    var s=m[2]||(m[3]?'lar':m[4]);
    return connue(s)&&(!de||s===de)&&m[5]===discipline(s)?path:'';
  }
  var depuis=params.get('depuis')||'';
  var cible=route(depuis);
  // Les anciennes cartes n’indiquent pas la page : accepter le référent du site si c’est bien la matière.
  if(!cible&&document.referrer){
    var ref=new URL(document.referrer);
    var root=new URL('../',location.href);
    if(ref.origin===root.origin&&ref.pathname.startsWith(root.pathname)){
      var chemin=ref.pathname.slice(root.pathname.length);
      if(chemin==='exercices/'||chemin==='exercices/index.html')cible='exercices/index.html';
      else cible=route(chemin.endsWith('/')?chemin+'index.html':chemin);
    }
  }
  if(!cible&&connue(de)&&matiere){
    var prefix=SERIES_RACINE.includes(de)?de:de==='lar'?'la/l-ar':'annales-par-serie/'+de;
    cible=prefix+'/'+discipline(de)+'/index.html';
  }
  if(!cible)return;
  liens.forEach(function(a){
    if(modern.length||/retour|chapitres|exercices/i.test(a.textContent)){
      a.setAttribute('href','../'+cible+(cible==='exercices/index.html'?'':'#exercices'));
      a.textContent='← Retour aux chapitres';
    }
  });
})();
