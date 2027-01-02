/* Marque du site (une par feuille, voir document.css). « 1 » : corrigés rédigés, avec la mention « ne doit pas être vendu ».
   « sujet » : sujets transcrits et documents officiels transcrits, marque de provenance seule (accord d’Ousmane, 31/12/2026). */
(function(){
  var transcrit=document.querySelector('meta[name=annales-sujet-transcrit]'),corrige=/\/corrections\//.test(location.pathname);
  if(transcrit||corrige)document.documentElement.setAttribute('data-marque',transcrit||/officiel/i.test(location.pathname)?'sujet':'1');
})();
/* Sujets transcrits ouverts seuls : mention discrète en bas (accord d’Ousmane, 31/12/2026).
   Dans le lecteur intégré, annales-ui.js pose déjà la même mention. */
if(document.querySelector('meta[name=annales-sujet-transcrit]')&&window.self===window.top)(function(){
  var st=document.createElement('style');
  st.textContent='main::after{content:"Annales du Sénégal · annalesdusenegal.com";display:block;margin:.6rem 0 0;text-align:center;direction:ltr;font:500 12px/1.4 system-ui,sans-serif;color:inherit;opacity:.8}';
  document.head.appendChild(st);
})();
/* Formules scientifiques (20/12/2026) : KaTeX, choisi plus léger que MathJax
   pour un site statique lu sur téléphone. Chargé seulement si la page contient
   des formules \(...\), \[...\] ou $$...$$, pour ne pas alourdir les autres
   pages. Convention pour tous les périmètres : écrire les fractions, racines,
   puissances, indices, intégrales et symboles en LaTeX entre \( et \), les
   formules centrées entre \[ et \], résultat final encadré avec \boxed{...}
   ou la classe .doc-res. Corrigés maths/sciences aussi détaillés que
   nécessaire, aucune limite d'une page pour les corrigés. */
window.__annalesMathReady=(function(){
  var main=document.querySelector('main'); if(!main)return Promise.resolve(false);
  var txt=main.textContent||'';
  if(!/\\\(|\\\[|\$\$/.test(txt))return Promise.resolve(false);
  var base='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/';
  function css(href){return new Promise(function(res){var l=document.createElement('link');l.rel='stylesheet';l.href=href;l.onload=function(){res(true)};l.onerror=function(){res(false)};document.head.appendChild(l)})}
  function js(src){return new Promise(function(res){var s=document.createElement('script');s.src=src;s.onload=function(){res(true)};s.onerror=function(){res(false)};document.head.appendChild(s)})}
  return Promise.race([
    css(base+'katex.min.css').then(function(){return js(base+'katex.min.js')})
      .then(function(){return js(base+'contrib/auto-render.min.js')})
      .then(function(){
        if(window.renderMathInElement){
          renderMathInElement(main,{delimiters:[
            {left:'\\[',right:'\\]',display:true},
            {left:'$$',right:'$$',display:true},
            {left:'\\(',right:'\\)',display:false}
          ],throwOnError:false,strict:false});
          document.documentElement.classList.add('doc-math');
          return true;
        }
        return false;
      }),
    new Promise(function(res){setTimeout(function(){res(false)},4000)})
  ]).catch(function(){return false});
})();
/* Mise en forme « fiches » (20/12/2026) : étiquetage de présentation seule.
   Aucun texte n'est modifié, sauf l'encadré jaune des sujets retranscrits,
   réduit à une petite référence de deux lignes maximum pour que le sujet
   remonte. Les énoncés restent fidèles au texte original. */
(function(){
  var main=document.querySelector('main'); if(!main)return;
  // Titres d'exercice / de partie : classes pour les bandeaux colorés.
  main.querySelectorAll('h2,h3').forEach(function(h){
    var t=(h.textContent||'').trim();
    if(/^(exercice|probl[èe]me)\b/i.test(t))h.classList.add('doc-exo');
    else if(/^(d[ée]finitions?|propri[ée]t[ée]s?|th[ée]or[èe]me)\b/i.test(t))h.classList.add('doc-def');
    else if(/^(m[ée]thode|d[ée]marche|plan|astuces?)\b/i.test(t))h.classList.add('doc-methode');
    else if(/^exemples?\b/i.test(t))h.classList.add('doc-exemple');
    else if(/^conclusion\b/i.test(t))h.classList.add('doc-conclusion');
    else if(/^(attention|pi[èe]ges?|erreurs?\s+fr[ée]quentes?)\b/i.test(t))h.classList.add('doc-attention');
    else if(/^(partie|sujet\s*\d|dissertation|commentaire|texte|question\s*\d|i{1,3}\s*[.)-])/i.test(t))h.classList.add('doc-partie');
  });
  // Couleurs de lisibilité (20/12/2026 20 h 54) : paragraphes ouvrant sur
  // Définition / Méthode / Attention / Remarque, étiquetés par rôle.
  main.querySelectorAll('p').forEach(function(p){
    var t=(p.textContent||'').trim();
    if(/^d[ée]finitions?\s*:/i.test(t))p.classList.add('doc-def');
    else if(/^(m[ée]thode|d[ée]marche|astuce)\s*:/i.test(t))p.classList.add('doc-methode');
    else if(/^exemples?\s*:/i.test(t))p.classList.add('doc-exemple');
    else if(/^probl[ée]matique\s*:/i.test(t))p.classList.add('doc-problematique');
    else if(/^arguments?\s*:/i.test(t))p.classList.add('doc-argument');
    else if(/^conclusion\s*:/i.test(t))p.classList.add('doc-conclusion');
    else if(/^(attention|pi[èe]ge)\s*:/i.test(t))p.classList.add('doc-attention');
    else if(/^(remarques?|note)\s*:/i.test(t))p.classList.add('doc-remarque');
  });
  // Résultats encadrés : le <strong> final d'un paragraphe de corrigé,
  // quand il porte une égalité ou une réponse. Présentation seule.
  if(document.querySelector('meta[name=annales-corrige-redige]')){
    main.querySelectorAll('p > strong:last-child').forEach(function(s){
      var t=(s.textContent||'').trim();
      if(t.length>140)return;
      if(/=/.test(t)||/^(r[ée]ponse|solutions?|r[ée]sultat|donc|d['’]o[ùu])\b/i.test(t))s.classList.add('doc-res');
    });
  }
  // Encadré jaune des sujets retranscrits : petite référence seulement.
  if(document.querySelector('meta[name=annales-sujet-transcrit]')){
    var bandeau=main.querySelector('.bandeau');
    var src=bandeau?(bandeau.textContent||'').match(/Source\s*:\s*(Office du Bac|web)/i):null;
    var partielle=bandeau&&/partiell/i.test(bandeau.textContent||'');
    var ref=(src&&/office/i.test(src[1]))
      ? 'Sujet retranscrit depuis l’Office du Bac — transcription '+(partielle?'partielle ':'')+'non officielle.'
      : 'Sujet retranscrit (source : web) — transcription '+(partielle?'partielle ':'')+'non officielle.';
    main.querySelectorAll('.warn').forEach(function(w){w.textContent=ref});
  }
})();
/* Format « document » : classe de page, badge en tête, encadré non officiel après le contenu. */
(function(){
  var b=document.body; if(!b)return;
  var main=b.querySelector('main');
  if(!main){main=document.createElement('main');while(b.firstChild){if(b.firstChild.nodeName==='SCRIPT'){b.removeChild(b.firstChild);continue}main.appendChild(b.firstChild)}b.appendChild(main)}
  b.classList.add('doc-page');
  if(document.querySelector('meta[name=annales-sujet-transcrit]'))return;
  if(document.querySelector('meta[name=annales-corrige-officiel]'))return;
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
})();
// 2. page regroupant plusieurs années : n'afficher que la section demandée par l'ancre (#2026-g1)
(function(){
  var main=document.querySelector('main'); if(!main)return;
  function isStart(n){return n.nodeType===1&&n.id&&/^\d{4}(-|$)/.test(n.id)}
  function apply(){
    var id;try{id=decodeURIComponent((location.hash||'').slice(1))}catch{return}
    var all=[].slice.call(main.querySelectorAll('[id]')).filter(isStart);
    if(!id||all.length<2)return;
    var t=document.getElementById(id); if(!t||!isStart(t))return;
    var parent=t.parentNode, kids=[].slice.call(parent.childNodes), keep=false, mine=false;
    kids.forEach(function(n){
      if(n.nodeType===1&&(n.classList.contains('doc-notice')||n.classList.contains('doc-outils'))){n.style.display='';return}
      if(isStart(n)||(n.nodeType===1&&n.tagName===t.tagName&&n.id&&/^\d{4}/.test(n.id)))mine=(n===t);
      else if(n.nodeType===1&&n.tagName===t.tagName&&t.tagName.charAt(0)==='H'&&n.tagName===t.tagName)mine=false;
      if(n.nodeType===1){
        if(n===t){mine=true}
        // un titre de même niveau sans identifiant d'année termine la section
        if(mine===false&&!isStart(n)&&/^H[1-3]$/.test(n.tagName)&&n.tagName>t.tagName)mine=false;
        n.style.display=mine?'':'none';
      }
    });
    // un titre de niveau supérieur ou égal sans ancre (ex. h1 d'intro) reste masqué s'il suit la section : acceptable
    var h1=main.querySelector('h1'); if(h1)h1.style.display='';
    window.scrollTo(0,0);
  }
  apply();
  window.addEventListener('hashchange',function(){
    if(document.documentElement.classList.contains('doc-lecture')&&/(?:19|20)\d{2}/.test(location.hash))location.reload();
    else if(!document.documentElement.classList.contains('doc-lecture'))apply();
  });
})();
// 3. mise en pages « feuilles » : chaque partie (bandeau, exercice, remarques) devient une feuille A4 à feuilleter
(function(){
  if(new URLSearchParams(location.search).get('lecture')==='document'||document.querySelector('meta[name=annales-corrige-redige]')||document.querySelector('meta[name=annales-sujet-transcrit]'))return;
  var main=document.querySelector('main'); if(!main)return;
  var kids=[].slice.call(main.childNodes);
  var starts=function(n){return n.nodeType===1&&(n.classList.contains('ex')||n.id==='remarques')};
  var groups=[], cur=[];
  kids.forEach(function(n){
    if(starts(n)&&cur.length){groups.push(cur);cur=[]}
    cur.push(n);
  });
  if(cur.length)groups.push(cur);
  // une seule partie : toute la fiche tient sur une feuille A4 (sans navigation)
  if(groups.filter(function(g){return g.some(starts)}).length<2){
    var solo=document.createElement('div');solo.className='sheets';
    var one=document.createElement('section');one.className='sheet';one.setAttribute('aria-label','Feuille 1');
    kids.forEach(function(n){one.appendChild(n)});solo.appendChild(one);main.appendChild(solo);
    return;
  }
  var wrap=document.createElement('div');wrap.className='sheets';
  var sheets=groups.map(function(g,i){
    var s=document.createElement('section');s.className='sheet';s.setAttribute('aria-label','Feuille '+(i+1));
    g.forEach(function(n){s.appendChild(n)});
    wrap.appendChild(s);return s;
  });
  main.appendChild(wrap);
  var nav=function(){
    var d=document.createElement('nav');d.className='sheet-nav';
    d.innerHTML='<button type="button" data-dir="-1">← Feuille précédente</button><span class="sheet-count"></span><button type="button" data-dir="1">Feuille suivante →</button>';
    return d;
  };
  var top=nav(), bottom=nav();
  wrap.parentNode.insertBefore(top,wrap);
  wrap.parentNode.insertBefore(bottom,wrap.nextSibling);
  var pos=0;
  function show(i){
    pos=Math.max(0,Math.min(sheets.length-1,i));
    sheets.forEach(function(s,k){s.hidden=(k!==pos)});
    [top,bottom].forEach(function(d){
      d.querySelector('.sheet-count').textContent='Feuille '+(pos+1)+' / '+sheets.length;
      d.querySelectorAll('button').forEach(function(b){
        b.disabled=(b.dataset.dir==='-1'&&pos===0)||(b.dataset.dir==='1'&&pos===sheets.length-1);
      });
    });
    window.scrollTo(0,0);
  }
  [top,bottom].forEach(function(d){
    d.addEventListener('click',function(e){
      var b=e.target.closest('button'); if(!b)return;
      show(pos+parseInt(b.dataset.dir,10));
    });
  });
  document.addEventListener('keydown',function(e){
    if(e.target.closest&&e.target.closest('input,textarea,select'))return;
    if(e.key==='ArrowRight')show(pos+1);
    if(e.key==='ArrowLeft')show(pos-1);
  });
  window.addEventListener('beforeprint',function(){sheets.forEach(function(s){s.hidden=false})});
  window.addEventListener('afterprint',function(){show(pos)});
  show(0);
})();

if(new URLSearchParams(location.search).get('lecture')==='document'||document.querySelector('meta[name=annales-corrige-redige]')||document.querySelector('meta[name=annales-sujet-transcrit]')){
// Lecture intégrée : feuilles A4 successives, comme le lecteur de PDF, sans convertir le contenu.
(function(){
  var main=document.querySelector('main');
  if(!main||main.querySelector('.sheets'))return;
  var largeur=794, hauteur=1123, marge=48;
  var html=document.documentElement;
  html.classList.add('doc-lecture');
  var wrap=document.createElement('div');wrap.className='sheets doc-feuilles';wrap.setAttribute('aria-label',html.querySelector('meta[name=annales-sujet-transcrit]')?'Pages du sujet transcrit':'Pages du corrigé');
  // Une ancre d’épreuve doit garder sa session, y compris les anciens identifiants
  // qui commencent par le nom de la série plutôt que par l’année.
  function isoler(){
    var id;try{id=decodeURIComponent(location.hash.slice(1))}catch{return}
    var t=id&&document.getElementById(id);
    if(!t||!main.contains(t))return;
    if(/^H[1-4]$/.test(t.tagName)&&/(?:19|20)\d{2}/.test(id)){
      var l=Number(t.tagName[1]),parent=t.parentElement;
      var contenu=false,termine=false;
      for(var n of parent.children){
        if(n===t){n.hidden=false;n.style.display='';contenu=true;continue}
        if(contenu&&/^H[1-4]$/.test(n.tagName)&&Number(n.tagName[1])<=l)termine=true;
        if(!n.matches('.doc-notice')&&(!contenu||termine))n.hidden=true;
      }
    }else if(t.matches('article,section')&&Array.from(t.parentElement.children).some(function(n){return n!==t&&n.matches('article[id],section[id]')})){
      for(var n of t.parentElement.children)if(n!==t&&n.matches('article,section')&&!n.matches('.doc-notice'))n.hidden=true;
    }
  }
  isoler();
  function poserEntetes(){
    var metadonnees=document.getElementById('annales-entetes');
    if(!metadonnees)return;
    var index,id;
    try{index=JSON.parse(metadonnees.textContent);id=decodeURIComponent(location.hash.slice(1))}catch{return}
    function ajoute(parent,tag,classe,texte){
      var n=document.createElement(tag);if(classe)n.className=classe;
      if(texte)n.textContent=texte;parent.appendChild(n);return n;
    }
    function fabrique(d){
      var boite=document.createElement('div');boite.className='doc-entete-bac';
      boite.dir='ltr';boite.lang='fr';boite.setAttribute('role','group');
      boite.setAttribute('aria-label','Références de l’épreuve');
      var ligne=ajoute(boite,'div','doc-bac-ligne');
      var src=ajoute(ligne,'div','doc-bac-source');
      if(document.querySelector('meta[name=annales-corrige-marque]')){
        boite.classList.add('doc-entete-annales');
        var logo=ajoute(src,'img','doc-logo-annales');
        logo.src=new URL('../logo.png',document.currentScript.src).href;
        logo.width=52;logo.height=52;logo.alt='';
        ajoute(src,'strong',null,'Annales du Sénégal');
        ajoute(src,'div','doc-bac-label','Corrigé pédagogique');
      }else{
        ajoute(src,'div','doc-bac-label','Sujet de référence');
        ajoute(src,'strong',null,'Office du Baccalauréat');
        ajoute(src,'div',null,'Baccalauréat du Sénégal');
      }
      var ref=ajoute(ligne,'div','doc-bac-meta');
      var series=d.series;
      if(boite.classList.contains('doc-entete-annales')){
        var imprimees=document.querySelector('meta[name=annales-series-imprimees]');
        if(imprimees?.content)series=imprimees.content.split('|').map(s=>s.trim()).filter(Boolean);
      }
      ajoute(ref,'div','doc-bac-label',series.length===1?'Série':'Séries');
      ajoute(ref,'strong','doc-bac-series',series.join(' · '));
      var session=[d.annee,d.groupe].filter(Boolean).join(' · ');
      if(session)ajoute(ref,'div',null,session);
      ajoute(ref,'div','doc-bac-code','Code : '+(d.code||'non reproduit'));
      var titre=ajoute(boite,'div','doc-bac-titre');
      if(d.matiere)ajoute(titre,'strong',null,d.matiere);
      ajoute(titre,'span','doc-bac-non-officiel','Corrigé non officiel');
      if(d.sujet){
        var a=ajoute(titre,'a','doc-bac-sujet','Voir le sujet original');
        a.href=d.sujet;a.target='_blank';a.rel='noopener';
      }
      return boite;
    }
    var aLaCle=function(k){return Object.prototype.hasOwnProperty.call(index,k)};
    if(id&&aLaCle(id)){
      main.insertBefore(fabrique(index[id]),main.firstChild);
    }else if(aLaCle('')){
      main.insertBefore(fabrique(index['']),main.firstChild);
    }else{
      // En accès direct à un recueil, chaque section reçoit sa propre référence.
      Object.keys(index).forEach(function(k){
        var cible=document.getElementById(k);
        if(cible&&main.contains(cible)){
          var entete=fabrique(index[k]);
          if(cible.matches('section,article'))cible.prepend(entete);
          else cible.before(entete);
        }
      });
    }
  }
  poserEntetes();
  var sources=[].slice.call(main.childNodes);
  main.appendChild(wrap);
  var page=null;
  var fittable=typeof window.ResizeObserver==='function';
  function ajuste(){
    var scale=Math.min(1,wrap.clientWidth/largeur);
    if(!scale)return;
    for(var slot of wrap.children){
      var s=slot.firstElementChild;
      s.style.transform='scale('+scale+')';
      var h=Math.ceil(s.offsetHeight*scale);
      if(slot.style.height!==h+'px')slot.style.height=h+'px';
    }
  }
  var ro=fittable?new ResizeObserver(ajuste):null;
  if(ro)ro.observe(wrap);
  function cree(){
    var slot=document.createElement('div');slot.className='doc-feuille-slot';
    var sheet=document.createElement('section');sheet.className='sheet doc-feuille';sheet.setAttribute('aria-label','Page '+(wrap.childElementCount+1));
    var corps=document.createElement('div');corps.className='doc-feuille-corps';
    sheet.append(corps);slot.append(sheet);wrap.append(slot);
    if(ro)ro.observe(sheet);
    return corps;
  }
  function visible(n){return n.nodeType===1?!n.hidden&&getComputedStyle(n).display!=='none'&&!['SCRIPT','STYLE','TEMPLATE'].includes(n.tagName):n.nodeType===3&&!!n.textContent.trim()}
  function blocs(n,origine){
    if(n.nodeType!==1||!['SECTION','ARTICLE'].includes(n.tagName)||n.matches('.doc-notice,.schema,.rep,.formule,[data-no-split]'))return [{n:n,origine:origine}];
    var enfants=[].slice.call(n.childNodes).filter(visible);
    // Garder les conteneurs en grille et les petits ensembles intacts.
    if(enfants.length<2||getComputedStyle(n).display!=='block')return [{n:n,origine:origine}];
    return enfants.map(function(e,i){return {n:e,origine:n,premier:i===0}});
  }
  function remplir(){
    var visibles=sources.filter(visible);
    // Des corrigés anciens mettent tout le texte dans un article unique.
    if(visibles.length===1&&visibles[0].nodeType===1&&visibles[0].tagName==='ARTICLE'){
      visibles=[].slice.call(visibles[0].childNodes).filter(visible);
    }
    var groupes=visibles.flatMap(function(n){return blocs(n,null)});
    if(!groupes.length){wrap.remove();html.classList.remove('doc-lecture');return}
    var dernier=null,conteneur=null;
    var origineVue=new WeakSet();
    function attache(bloc){
      if(!page)page=cree();
      if(bloc.origine){
        if(!conteneur||dernier!==bloc.origine||conteneur.parentNode!==page){
          conteneur=bloc.origine.cloneNode(false);
          if(origineVue.has(bloc.origine))conteneur.removeAttribute('id');
          page.append(conteneur);
        }
        conteneur.append(bloc.n);
        dernier=bloc.origine;
      }else{
        page.append(bloc.n);dernier=null;conteneur=null;
      }
    }
    function occupe(except){
      return Array.from(page.childNodes).some(function(q){return q===except?q.childNodes.length>1:visible(q)});
    }
    var hauteurUtilisable=hauteur-2*marge;
    function estTitre(bloc){return bloc.n.nodeType===1&&bloc.n.matches('h1,h2,h3,h4,h5,h6,p.q,.doc-entete-bac')}
    // Hauteur réelle prise par la suite d'un titre (titres voisins compris, puis premier bloc de réponse).
    // Une suite plus haute qu'une feuille entière ne peut pas être gardée avec son titre : 70 px comme avant.
    function placeSuite(i){
      var d=dernier,c=conteneur,avantSuite=page.offsetHeight,poses=[],j=i+1;
      for(;j<groupes.length;j++){attache(groupes[j]);poses.push(groupes[j].n);if(!estTitre(groupes[j]))break}
      var place=page.offsetHeight-avantSuite;
      poses.reverse().forEach(function(n){var p=n.parentNode;n.remove();if(p!==page&&!p.childNodes.length)p.remove()});
      dernier=d;conteneur=c;
      return place+150>hauteurUtilisable?70:place;
    }
    groupes.forEach(function(bloc,i){
      // Mesurer avec le bloc suivant pour ne pas isoler un titre au bas d’une feuille.
      var titre=estTitre(bloc);
      var avant=page&&page.childNodes.length>0;
      attache(bloc);
      var parent=bloc.n.parentNode;
      var utile=parent===page?Array.from(page.childNodes).some(function(q){return q!==bloc.n&&visible(q)}):occupe(parent);
      var reserve=titre&&avant&&utile&&i+1<groupes.length?placeSuite(i):0;
      if(avant&&utile&&page.offsetHeight+reserve>hauteurUtilisable){
        bloc.n.remove();
        if(parent!==page&&!parent.childNodes.length)parent.remove();
        page=cree();dernier=null;conteneur=null;attache(bloc);
      }
      if(bloc.origine)origineVue.add(bloc.origine);
    });
    // Les nœuds déplacés sont conservés sans duplication de texte ni de commandes.
    sources.forEach(function(n){if(n.parentNode===main)n.remove()});
    ajuste();
    requestAnimationFrame(ajuste);
    document.fonts?.ready.then(ajuste);
    window.addEventListener('resize',ajuste,{passive:true});
  }
  // Stabiliser les polices avant le calcul des sauts de page.
  Promise.all([window.__annalesMathReady||Promise.resolve(false),document.fonts?.ready?Promise.race([document.fonts.ready,new Promise(function(resolve){setTimeout(resolve,700)})]):Promise.resolve()]).then(remplir);})();
}
