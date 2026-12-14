/* Format « document » : classe de page, badge en tête, encadré non officiel après le contenu, impression en PDF. */
(function(){
  var b=document.body; if(!b)return;
  var main=b.querySelector('main');
  if(!main){main=document.createElement('main');while(b.firstChild){if(b.firstChild.nodeName==='SCRIPT'){b.removeChild(b.firstChild);continue}main.appendChild(b.firstChild)}b.appendChild(main)}
  b.classList.add('doc-page');
  var txt=function(n){return (n.textContent||'').toLowerCase()};
  // 1. le texte « non officiel » de l'en-tête devient un badge ; l'encadré complet est placé à la fin
  var box=main.querySelector('.avis,.nb,.doc-notice');
  var already=main.querySelector('.doc-notice');
  if(!already){
    var cand=box;
    if(!cand){var ps=main.querySelectorAll('p');for(var i=0;i<ps.length&&i<6;i++){if(/non officiel/.test(txt(ps[i]))){cand=ps[i];break}}}
    var note=document.createElement('aside');note.className='doc-notice';
    var msg=cand?cand.innerHTML:'Corrigé rédigé, non officiel.';
    note.innerHTML='<strong>⚠ Corrigé non officiel</strong>'+msg.replace(/<strong>\s*NON OFFICIEL\s*<\/strong>\s*·?\s*/i,'')+'<p>Il propose une façon de répondre au sujet ; il peut contenir des erreurs. Comparez avec votre cours et faites-le relire par un professeur.</p>';
    if(cand&&cand.parentNode){var badge=document.createElement('p');badge.innerHTML='<span class="doc-badge">Corrigé non officiel — voir l’encadré en fin de document</span>';cand.parentNode.replaceChild(badge,cand)}
    else if(main.firstElementChild){var bd=document.createElement('p');bd.innerHTML='<span class="doc-badge">Corrigé non officiel — voir l’encadré en fin de document</span>';main.insertBefore(bd,main.firstElementChild)}
    main.appendChild(note);
  }
  // 2. outils : imprimer / enregistrer en PDF
  if(!main.querySelector('.doc-outils')){
    var o=document.createElement('div');o.className='doc-outils';
    var p=document.createElement('button');p.type='button';p.textContent='⬇ Enregistrer en PDF / imprimer';p.onclick=function(){window.print()};
    o.appendChild(p);main.appendChild(o);
  }
})();
