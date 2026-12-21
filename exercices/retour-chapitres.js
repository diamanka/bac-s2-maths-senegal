(function(){
  // Bouton « Retour aux chapitres » : revient à la liste des chapitres
  // de la série et de la matière d'où l'on vient (?de=<série>), pour
  // toutes les séries — S1/S2/L'1/L2 (pages à la racine) comme les
  // autres séries (pages sous annales-par-serie/<série>/<matière>/).
  // Redistribution 21/12/2026 : fiches et exercices suivent les mêmes
  // regroupements que les sujets.
  var params=new URLSearchParams(location.search);
  var de=(params.get('de')||'').toLowerCase();
  var file=location.pathname.split('/').pop().replace(/\.html$/,'');
  var MATIERES=[[/^maths-tc-|^maths-s1-/,'maths'],[/^maths-l1l2-/,'maths'],
    [/^pc-s2-/,'physique'],[/^pc-l1l2-/,'physique'],[/^svt-/,'svt'],
    [/^francais-/,'francais'],[/^philo-/,'philosophie'],[/^anglais-/,'anglais'],
    [/^histoire-|^geo-/,'histoire-geographie'],[/^economie-/,'economie'],
    [/^(allemand|espagnol|portugais|arabe|italien|russe)-/,'$1']];
  var matiere='';
  for(var i=0;i<MATIERES.length;i++){var m=file.match(MATIERES[i][0]);
    if(m){matiere=MATIERES[i][1].replace('$1',m[1]||'');break;}}
  var SERIES_RACINE={s1:1,s2:1,l1:1,l2:1};
  var SERIES_AUTRES={s1a:1,s2a:1,'s1a-s2a':1,s3:1,s4:1,s5:1,'s4-s5':1,
    la:1,lar:1,steg:1,stidd:1,'t1-t2':1,f6:1};
  if(!de||!matiere)return;
  var cible;
  if(SERIES_RACINE[de])cible='../'+de+'/'+matiere+'/index.html#exercices';
  else if(SERIES_AUTRES[de])cible='../annales-par-serie/'+de+'/'+matiere+'/index.html#exercices';
  else return;
  var liens=document.querySelectorAll('a[href="../index.html"],a[href="./index.html"],a[href="index.html"]');
  liens.forEach(function(a){
    if(/retour|chapitres|exercices/i.test(a.textContent)){
      a.setAttribute('href',cible);
      a.textContent='← Retour aux chapitres';
    }
  });
})();
