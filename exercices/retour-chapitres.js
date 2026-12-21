/* Retour uniformisé (21/12/2026) : vers la liste des chapitres de la série/matière d'origine. */
(function(){
  var liens=document.querySelectorAll('a.retour-chapitres');
  if(!liens.length)return;
  var series=(liens[0].dataset.series||'').split(' ').filter(Boolean);
  var matiere=liens[0].dataset.matiere||'';
  var labels={s1:'S1',s2:'S2',s1a:'S1A',s2a:'S2A',s3:'S3',l1:"L'1",l2:'L2',la:'LA',lar:'L-AR'};
  var choisie=null;
  try{
    var de=new URLSearchParams(location.search).get('de');
    if(de&&series.indexOf(de)>-1)choisie=de;
    if(!choisie&&document.referrer){
      var seg=new URL(document.referrer).pathname.split('/').filter(Boolean);
      for(var i=0;i+1<seg.length;i++){
        if(series.indexOf(seg[i])>-1&&seg[i+1]===matiere){choisie=seg[i];break;}
      }
    }
  }catch(e){}
  if(!choisie)return;
  liens.forEach(function(a){
    a.href='../'+choisie+'/'+matiere+'/#exercices';
    a.textContent='\u2190 Chapitres '+(a.dataset.matiereLabel||'')+' '+(labels[choisie]||choisie.toUpperCase());
  });
})();
