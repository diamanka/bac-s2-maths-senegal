/* Simulation : quiz de révision par chapitre (demande d'Ousmane, 29/12/2026).
   Sans compte : la progression reste sur l'appareil de l'élève (localStorage). Questions : tools/simulation/*.txt. */
(function(){
'use strict';
var M=document.getElementById('sim'),V=M.dataset.v,CLE='abs-simulation',cat=[],cours={},minuteur,examen='Bac';
var NE=20,DUREE=30*60;
var CLASSES=[['CM2',[]],['Sixième',[]],['Cinquième',[]],['Quatrième',[]],['Troisième',[],'BFEM'],['Seconde',['S','L']],['Première',['S1','S2','L1','L2']],['Terminale',['S1','S2','S2A','S4','S5','L1','L2']]];
var E=lire();
function lire(){var x;try{x=JSON.parse(localStorage.getItem(CLE))}catch(e){}return x&&x.v===1?x:{v:1,choix:{},p:{},quiz:null,h:[]}}
function garder(){try{localStorage.setItem(CLE,JSON.stringify(E))}catch(e){}}
function el(t,c,x){var n=document.createElement(t);if(c)n.className=c;if(x!=null){x=String(x);if(x.indexOf('\u2067')<0)n.textContent=x;else x.split(/[\u2067\u2069]/).forEach(function(y,i){if(!y)return;if(i%2){var b=document.createElement('bdi');b.className='ar';b.dir='rtl';b.lang='ar';b.textContent=y;n.append(b)}else n.append(y)})}return n}
function bt(t,c,f){var b=el('button',c,t);b.type='button';b.onclick=f;return b}
function lienA(t,h,c){var a=el('a',c,t);a.href=h;a.target='_blank';a.rel='noopener';return a}
function melanger(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),x=a[i];a[i]=a[j];a[j]=x}return a}
/* Formules : KaTeX, comme dans les fiches. */
var maths;
function formules(){return maths||(maths=new Promise(function(ok){
  var b='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/',l=el('link');l.rel='stylesheet';l.href=b+'katex.min.css';document.head.append(l);
  function js(u,f){var s=el('script');s.src=u;s.onload=f;s.onerror=function(){maths=null;ok(false)};document.head.append(s)}
  js(b+'katex.min.js',function(){js(b+'contrib/auto-render.min.js',function(){ok(true)})});
}))}
function rendre(n){formules().then(function(ok){if(ok&&window.renderMathInElement)renderMathInElement(n,{delimiters:[{left:'\\(',right:'\\)',display:false}],throwOnError:false,strict:false})});return n}
function vue(){clearInterval(minuteur);M.replaceChildren.apply(M,arguments);rendre(M);var h=M.querySelector('h2');if(h){h.tabIndex=-1;h.focus({preventScroll:true})}window.scrollTo(0,0)}
function charger(id){return cours[id]?Promise.resolve(cours[id]):fetch('donnees/'+id+'.json?v='+V).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){return cours[id]=d})}
function panne(){var b=el('div','bloc');b.append(el('h2','','La page n’a pas pu se charger'),el('p','','Vérifiez votre connexion, puis réessayez.'),bt('Réessayer','b',function(){location.reload()}));vue(b)}
function aller(h){if(location.hash===h||(!h&&!location.hash))afficher();else location.hash=h}

/* --- Progression --- */
function notes(id){return E.p[id]||(E.p[id]={})}
function bilan(id,qs){var p=notes(id),vus=0,ok=0;qs.forEach(function(q){if(p[q.id]){vus++;ok+=p[q.id][0]}});return {vus:vus,ok:ok,n:qs.length,pc:Math.round(100*ok/qs.length)}}
/* Jugé sur les questions déjà vues, pour rester cohérent avec la note du quiz ; « Bien maîtrisé » demande 80 % de tout le chapitre. */
function niveau(b){var t=b.vus?100*b.ok/b.vus:0;return !b.vus?['n0','Pas commencé']:b.pc>=80?['n3','Bien maîtrisé']:b.vus<Math.min(5,b.n)?['n0','En cours']:t>=80?['n3','Très bon début']:t>=50?['n2','En bonne voie']:['n1','Encore des lacunes']}
function barre(b){var d=el('div'),r=el('div','barre'),i=el('i'),n=niveau(b);i.style.width=b.pc+'%';r.append(i);r.setAttribute('role','img');r.setAttribute('aria-label',b.pc+' % maîtrisé');
  var p=el('p','mut');p.append(el('span','niv '+n[0],n[1]),b.vus&&b.vus<b.n?' · '+b.ok+' réussie'+(b.ok>1?'s':'')+' sur '+b.vus+' vue'+(b.vus>1?'s':'')+' ('+b.n+' en tout)':b.vus?' · '+b.ok+' réussie'+(b.ok>1?'s':'')+' sur '+b.n:' · '+b.n+' questions');d.append(r,p);return d}
function toutes(d){return d.chapitres.reduce(function(a,c){return a.concat(c.q)},[])}
/* --- Jours de suite et badges (demande d'Ousmane, 30/12/2026) : E.j = {d:dernier jour, n:suite, m:record}, E.b = {'matière/chapitre':[titre, matière, date]} --- */
function jour(k){var t=new Date();t.setDate(t.getDate()-(k||0));return t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0')}
function pointer(){var j=E.j||{n:0,m:0},a=jour();if(j.d===a)return;var n=j.d===jour(1)?j.n+1:1;E.j={d:a,n:n,m:Math.max(j.m||0,n)}}
function suite(){var j=E.j;return j&&(j.d===jour()||j.d===jour(1))?j.n:0}
function manque(b){var k=0;while(b.ok+k<b.n&&Math.round(100*(b.ok+k)/b.n)<80)k++;return k}
/* Donne les badges mérités et renvoie les nouveaux ; un badge gagné reste gagné. */
function badges(d){
  var B=E.b||(E.b={}),neufs=[],ou=d.matiere+' · '+d.classe,tous=true;
  d.chapitres.forEach(function(c){var k=d.id+'/'+c.id;if(!B[k]){if(bilan(d.id,c.q).pc>=80){B[k]=[c.titre,ou,Date.now()];neufs.push(c.titre)}else tous=false}});
  if(tous&&!B[d.id]){B[d.id]=['Toute la matière : '+d.matiere,ou,Date.now()+1];neufs.push(B[d.id][0])}
  if(neufs.length)garder();return neufs;
}
function carte(n,t){var c=el('div','carte');c.append(el('b','',n),el('span','',t));return c}
function progres(){
  var ok=0,B=E.b||{},ks=Object.keys(B).sort(function(x,y){return B[y][2]-B[x][2]}),ch=ks.filter(function(k){return k.indexOf('/')>0}).length,n=suite();
  Object.keys(E.p).forEach(function(i){Object.keys(E.p[i]).forEach(function(q){ok+=E.p[i][q][0]})});
  var b=el('div','bloc'),g=el('div','cartes');b.append(el('h2','','Vos progrès'));
  g.append(carte(n,n>1?'jours de suite':'jour de suite'),carte(ch,ch>1?'badges de chapitre':'badge de chapitre'),carte(ok,ok>1?'questions réussies':'question réussie'));b.append(g);
  b.append(el('p','mut',n&&E.j.d!==jour()?'Répondez à une question aujourd’hui pour passer à '+(n+1)+' jours de suite.':E.j&&E.j.m>1?'Votre record : '+E.j.m+' jours de suite.':'Revenez demain pour commencer une suite de jours.'));
  if(ks.length){var de=el('details','badges'),u=el('ul');de.append(el('summary','',ks.length>1?'Voir mes '+ks.length+' badges':'Voir mon badge'));ks.forEach(function(k){var li=el('li');li.append(el('b','',B[k][0]),el('span','mut',B[k][1]));u.append(li)});de.append(u);b.append(de)}
  else b.append(el('p','mut','Un badge se gagne quand 80 % des questions d’un chapitre sont réussies.'));
  return b;
}
function trouver(d,id){for(var i=0;i<d.chapitres.length;i++){var c=d.chapitres[i],q=c.q.find(function(x){return x.id===id});if(q)return {c:c,q:q}}}

/* --- Accueil : classe, série, matière --- */
function rangee(titre,liste,choisi,f){
  var d=el('div'),r=el('div','puces');d.append(el('h3','',titre));
  liste.forEach(function(x){var b=bt(x[0]+(x[2]?' – '+x[2]:'')+(x[1]?'':' · bientôt'),'puce',function(){f(x[0])});b.disabled=!x[1];b.setAttribute('aria-pressed',String(x[0]===choisi));r.append(b)});
  d.append(r);return d;
}
function nomSerie(s){return s==='L1'?'L’1':s}
function serieAffichee(d){
  var series=(d.series||'').trim().split(/\s+/).filter(Boolean).map(nomSerie);
  var choix=E.choix||{},s=nomSerie(choix.serie);
  // Un lien direct ou la reprise d'un quiz ne doivent pas hériter d'une autre classe/série.
  return choix.classe===d.classe&&series.indexOf(s)>=0?s:series.join(' / ');
}
function accueil(){
  var c=E.choix,b=el('div','bloc');b.append(el('h2','','Que voulez-vous réviser ?'));
  b.append(rangee('Votre classe',CLASSES.map(function(x){return [x[0],cat.some(function(m){return m.classe===x[0]}),x[2]]}),c.classe,function(v){E.choix={classe:v};garder();accueil()}));
  var ici=cat.filter(function(m){return m.classe===c.classe});
  if(ici.length){
    var ser=(CLASSES.find(function(x){return x[0]===c.classe})||[0,[]])[1];
    if(ser.length)b.append(rangee('Votre série',ser.map(function(s){return [nomSerie(s),ici.some(function(m){return m.series.indexOf(s)>=0})]}),c.serie,function(v){E.choix={classe:c.classe,serie:v};garder();accueil()}));
    if(c.serie||!ser.length){
      b.append(el('h3','','Votre matière'));
      ici.filter(function(m){return !ser.length||m.series.some(function(s){return nomSerie(s)===c.serie})}).forEach(function(m){b.append(bt(m.matiere+' · '+m.n+' questions','b',function(){aller('#'+m.id)}))});
    }
  }
  var parts=[];
  if(E.quiz&&Date.now()-E.quiz.d<864e5){var r=el('div','bloc');r.append(el('h2','','Votre quiz n’est pas terminé'),el('p','mut',E.quiz.titre),bt('Reprendre','b',function(){aller('#quiz')}));parts.push(r)}
  parts.push(b);
  if(Object.keys(E.p).length)parts.push(progres());
  var i=el('div','bloc');i.append(el('h2','','Comment ça marche'));var u=el('ul','l');
  ['Choisissez un chapitre et répondez à toutes ses questions, l’une après l’autre (12 à 15).','Si vous vous trompez, on vous explique pourquoi et on vous montre le passage de la fiche à relire.','Les questions ratées reviennent, jusqu’à ce que vous les réussissiez.','Un chapitre réussi à 80 % vous donne un badge, et chaque jour de révision compte dans votre suite de jours.','À la fin : votre note, vos points faibles et de vrais sujets d’examen sur ce chapitre.'].forEach(function(t){u.append(el('li','',t))});
  i.append(u,el('p','mut','C’est gratuit et sans compte. Votre progression reste sur cet appareil. D’autres classes et matières arrivent.'));
  if(Object.keys(E.p).length)i.append(bt('Effacer ma progression','lien',function(){if(confirm('Effacer toute votre progression et vos badges sur cet appareil ?')){E={v:1,choix:E.choix,p:{},quiz:null,h:[]};garder();accueil()}}));
  parts.push(i);vue.apply(null,parts);
}

/* --- Une matière : ses chapitres --- */
/* Questions d'un chapitre pas encore réussies : jamais vues ou ratées la dernière fois. */
function aFaire(d,c){var p=notes(d.id);return c.q.filter(function(q){return !p[q.id]||!p[q.id][0]})}
function nq(n){return n+' question'+(n>1?'s':'')}
function matiere(d){
  examen=d.examen||'Bac';badges(d);
  var t=el('div','bloc'),qs=toutes(d),B=E.b||{},nb=d.chapitres.filter(function(c){return B[d.id+'/'+c.id]}).length;t.append(el('h2','',d.matiere+' · '+d.classe+(d.series?' '+serieAffichee(d):'')),barre(bilan(d.id,qs)),el('p','mut','Badges : '+nb+' sur '+d.chapitres.length+' chapitres.'));
  var faibles=d.chapitres.map(function(c){return [c,bilan(d.id,c.q)]}).filter(function(x){return x[1].vus&&x[1].pc<80}).sort(function(a,b){return a[1].ok/a[1].vus-b[1].ok/b[1].vus});
  if(faibles.length)t.append(el('p','','Conseil : reprenez « '+faibles[0][0].titre+' », c’est votre chapitre à renforcer en premier.'));
  t.append(bt('Changer de classe ou de matière','lien',function(){aller('')}));
  var g=el('div','deux');
  d.chapitres.forEach(function(c){var b=bt('','bloc chap',function(){chapitre(d,c)});b.append(el('b','',c.titre),barre(bilan(d.id,c.q)));if(B[d.id+'/'+c.id])b.append(el('span','badge','Badge gagné'));g.append(b)});
  var x=el('div','bloc');x.style.marginTop='14px';x.append(el('h2','','Épreuve blanche'),el('p','',NE+(d.chapitres.length>NE?' questions tirées de différents chapitres':' questions sur tous les chapitres')+', en 30 minutes. Les corrections viennent à la fin, comme à l’examen.'),bt('Commencer l’épreuve','b',function(){demarrer(d,null)}));
  vue(t,g,x);
}
function chapitre(d,c){
  var b=el('div','bloc');b.append(bt('← Tous les chapitres','lien',function(){matiere(d)}),el('h2','',c.titre),barre(bilan(d.id,c.q)));
  var af=aFaire(d,c),vus=bilan(d.id,c.q).vus,partie=vus&&af.length&&af.length<c.q.length;
  if(partie)b.append(bt('Finir le chapitre : '+nq(af.length),'b',function(){demarrer(d,c,af)}));
  b.append(bt((vus?'Refaire tout le chapitre : ':'Commencer : ')+nq(c.q.length),partie?'b sec':'b',function(){demarrer(d,c)}),lienA('Lire la fiche d’abord','../'+c.fiche,'b sec'));
  if(c.exos)b.append(lienA('Exercices corrigés','../'+c.exos,'b sec'));
  b.append(sujetsBac(c));vue(b);
}
function sujetsBac(c){
  var ex=examen;
  var d=el('div');if(!c.bac.length)return d;
  d.append(el('h3','','De vrais sujets '+(ex==='Bac'?'de bac':'du '+ex)+' avec ce chapitre'));var r=el('div','puces');
  c.bac.slice(0,5).forEach(function(y){var a=lienA(ex+' '+y[0],'../'+y[1],'puce');a.style.textDecoration='none';r.append(a)});
  d.append(r,el('p','mut','Sujets du premier groupe : cherchez l’exercice qui porte sur ce chapitre.'));return d;
}

/* --- Choix des questions : ratées d'abord, puis jamais vues, puis déjà réussies ; du facile au difficile --- */
function choisir(id,qs){
  var p=notes(id);
  return melanger(qs).map(function(q){var x=p[q.id];return [x?(x[0]?2:0):1,q]}).sort(function(a,b){return a[0]-b[0]||(a[0]===1?a[1].n-b[1].n:0)||(a[0]===2?p[a[1].id][1]-p[b[1].id][1]:0)}).map(function(x){return x[1]}).sort(function(a,b){return a.n-b.n});
}
function demarrer(d,c,qs){
  var l;
  if(c)l=choisir(d.id,qs||c.q);
  else{ /* Épreuve : couvrir les chapitres si possible ; sinon tirer un sous-ensemble aléatoire. */
    var tas=d.chapitres.map(function(x){return melanger(x.q)}),ordre=d.chapitres.map(function(x,i){return i}).sort(function(a,b){return d.chapitres[b].bac.length-d.chapitres[a].bac.length});l=[];
    // Plus de chapitres que de questions : chacun doit pouvoir tomber lors d'une nouvelle épreuve.
    if(ordre.length>NE)ordre=melanger(ordre);
    for(var i=0;l.length<NE;i++){var t=tas[ordre[i%ordre.length]];if(t.length)l.push(t.pop())}
  }
  E.quiz={d:Date.now(),id:d.id,chap:c?c.id:null,titre:c?c.titre:'Épreuve blanche de '+d.matiere.toLowerCase(),l:l.map(function(q){return q.id}),i:0,r:{},essais:{},n:l.length,fin:c?0:Date.now()+DUREE*1000};
  garder();aller('#quiz');
}
function nombre(t){t=String(t).replace(/[\s\u202f\u00a0]/g,'').replace(/[−–]/g,'-').replace(',','.');var m=/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/.exec(t);return m?m[1]/m[2]:/^[-+]?(\d+(\.\d*)?|\.\d+)$/.test(t)?parseFloat(t):NaN}
/* Une question blanche vaut zéro dans l’épreuve, mais ne change pas la progression. */
function noter(z,q,ok){var r=z.r[q.id];if(!r||r[1]==null)return;notes(z.id)[q.id]=[ok?1:0,Date.now()];pointer()}
function passage(c,k,txt){var a=c.notions[k][1];return lienA(txt,'../'+c.fiche+'#:~:text='+encodeURIComponent(a).replace(/-/g,'%2D'))}

function quiz(d){
  examen=d.examen||'Bac';
  var z=E.quiz;if(!z||z.id!==d.id){aller('#'+d.id);return}
  if(z.fin&&Date.now()>=z.fin||z.i>=z.l.length){finir(d);return}
  var f=trouver(d,z.l[z.i]);if(!f){z.i++;garder();quiz(d);return}
  var q=f.q,c=f.c,retour=z.i>=z.n,b=el('div','bloc'),t=el('div','tete'),chrono=el('span'),fait=false;
  t.append(el('span','',retour?'On y revient':'Question '+(z.i+1)+' sur '+z.n),chrono);
  var pr=el('div','barre'),pi=el('i');pi.style.width=Math.round(100*Math.min(z.i,z.n)/z.n)+'%';pr.append(pi);
  var h=el('h2','',z.fin?'Épreuve blanche':c.titre);h.style.fontSize='1rem';
  b.append(t,pr,h,el('p','quest',q.t));
  var zone=el('div'),avis=el('div');avis.setAttribute('role','status');b.append(zone,avis);
  function valider(ok,donnee,remarque,clic){
    if(fait)return;fait=true;
    var premier=z.r[q.id]===undefined;
    if(premier){z.r[q.id]=[ok?1:0,donnee];noter(z,q,ok)}
    z.i++;
    if(z.fin){garder();quiz(d);return}
    if(!ok&&(z.essais[q.id]=(z.essais[q.id]||0)+1)<3)z.l.push(q.id);
    garder();
    [].forEach.call(zone.querySelectorAll('button,input'),function(x){x.disabled=true});
    if(q.c)[].forEach.call(zone.querySelectorAll('.rep'),function(x){if(x.dataset.k==='0'){x.classList.add('bon');x.prepend(el('em','','Bonne réponse'))}else if(x===clic){x.classList.add('faux');x.prepend(el('em','','Votre réponse'))}});
    var a=el('div','avis '+(ok?'bon':'faux')),p=el('p');p.append(el('strong','',ok?(premier?'Bravo, c’est juste.':'Voilà, c’est compris.'):'Ce n’est pas ça.'));
    if(!ok&&remarque)p.append(' '+remarque);a.append(p);
    if(!ok&&q.v)a.append(el('p','','La bonne réponse est \\('+q.v[0].replace(',','{,}')+'\\).'));
    a.append(el('p','',q.e));
    if(!ok){var r=el('p');r.append(passage(c,q.k,'Relire ce passage de la fiche : '+c.notions[q.k][0]));a.append(r)}
    var s=bt(z.i>=z.l.length?'Voir mon résultat':'Continuer','b',function(){quiz(d)});
    avis.append(a,s);
    if(window.signalerErreur)avis.append(bt('Signaler une erreur dans cette question','lien',function(){window.signalerErreur(d.classe+(d.series?' '+serieAffichee(d):'')+' '+d.matiere+', '+c.titre+', question '+q.id)}));
    rendre(b);s.focus({preventScroll:true});a.scrollIntoView({block:'nearest'});
  }
  if(q.c)melanger(q.c.map(function(x,i){return i})).forEach(function(i){var x=q.c[i],r=bt(x[0],'rep',function(){valider(i===0,i,x[1],r)});r.dataset.k=String(i);zone.append(r)});
  else{
    var fo=el('form','nb'),inp=el('input'),ok=el('button','b','Valider'),aide=el('p','mut','Écrivez un nombre, par exemple 12 ou 0,5.');inp.type='text';inp.inputMode='text';inp.autocomplete='off';inp.setAttribute('aria-label','Votre réponse');
    fo.append(inp,ok);fo.onsubmit=function(e){e.preventDefault();var n=nombre(inp.value);if(isNaN(n)){aide.textContent='Écrivez seulement un nombre, par exemple 12 ou 0,5.';inp.focus();return}valider(q.v.some(function(v){return Math.abs(nombre(v)-n)<1e-6}),inp.value.trim().slice(0,20),'')};
    zone.append(fo,aide);
  }
  if(z.fin)zone.append(bt('Passer cette question','lien',function(){valider(false,null,'')}));
  zone.append(bt('Arrêter et voir plus tard','lien',function(){aller('#'+d.id)}));
  vue(b);
  if(z.fin){var tic=function(){var s=Math.max(0,Math.round((z.fin-Date.now())/1000));chrono.textContent=Math.floor(s/60)+' min '+String(s%60).padStart(2,'0');if(!s){clearInterval(minuteur);finir(d)}};tic();minuteur=setInterval(tic,1000)}
}

/* --- Résultat : note, points faibles, suite conseillée --- */
function finir(d){
  var z=E.quiz,qs=z.l.slice(0,z.n).map(function(i){return trouver(d,i)}).filter(Boolean),bons=0,lac={};
  qs.forEach(function(x){var r=z.r[x.q.id];if(r&&r[0])bons++;else{if(!r){z.r[x.q.id]=[0,null];noter(z,x.q,false)}var k=x.c.id+'/'+x.q.k;(lac[k]=lac[k]||{c:x.c,k:x.q.k,n:0}).n++}});
  E.h=(E.h||[]).concat({d:Date.now(),id:z.id,c:z.chap,s:bons,n:qs.length}).slice(-40);E.quiz=null;garder();var neufs=badges(d);
  var pc=100*bons/qs.length,c=d.chapitres.find(function(x){return x.id===z.chap}),b=el('div','bloc');
  b.append(el('h2','',z.titre),el('p','note',String(Math.round(200*bons/qs.length)/10).replace('.',',')+' / 20'),el('p','mut',bons+' bonne'+(bons>1?'s':'')+' réponse'+(bons>1?'s':'')+' du premier coup sur '+qs.length));
  b.append(el('p','niv '+(pc>=80?'n3':pc>=50?'n2':'n1'),pc>=80?'Bien maîtrisé. Continuez comme ça.':pc>=50?'En bonne voie. Encore quelques points à revoir.':'Il y a encore des lacunes. C’est normal\u00a0: relisez la fiche, puis recommencez.'));
  if(c){var bc=bilan(d.id,c.q),mq=manque(bc);b.append(el('h3','','Tout le chapitre'),barre(bc));if(!E.b[d.id+'/'+c.id])b.append(el('p','','Encore '+nq(mq)+' à réussir pour gagner le badge de ce chapitre.'))}
  if(neufs.length){var gb=el('div','gagne');gb.append(el('strong','',neufs.length>1?'Nouveaux badges':'Nouveau badge'));neufs.forEach(function(x){gb.append(el('span','',x))});b.append(gb)}
  if(suite()>1)b.append(el('p','','Vous révisez depuis '+suite()+' jours de suite.'));
  var out=[b],ks=Object.keys(lac).sort(function(x,y){return lac[y].n-lac[x].n});
  if(ks.length){var l=el('div','bloc'),u=el('ul','l');l.append(el('h2','','À revoir en priorité'));ks.slice(0,6).forEach(function(k){var x=lac[k],li=el('li');li.append(passage(x.c,x.k,(c?'':x.c.titre+' : ')+x.c.notions[x.k][0]),' · '+x.n+' erreur'+(x.n>1?'s':''));u.append(li)});l.append(u);out.push(l)}
  var s=el('div','bloc');s.append(el('h2','','Et maintenant ?'));
  if(c){
    var af=aFaire(d,c),suiv=d.chapitres[d.chapitres.indexOf(c)+1],un=false;
    if(af.length&&af.length<c.q.length){un=true;s.append(bt(af.length>1?'Reprendre les '+nq(af.length)+' à revoir':'Reprendre la question à revoir','b',function(){demarrer(d,c,af)}))}
    if(suiv&&pc>=50){s.append(bt('Chapitre suivant : '+suiv.titre,un?'b sec':'b',function(){demarrer(d,suiv)}));un=true}
    s.append(bt('Refaire tout le chapitre',un?'b sec':'b',function(){demarrer(d,c)}));
    if(pc<50)s.append(lienA('Relire la fiche','../'+c.fiche,'b sec'));else if(c.exos)s.append(lienA('Passer aux exercices corrigés','../'+c.exos,'b sec'));
    if(pc>=50)s.append(sujetsBac(c));
  }
  s.append(bt('Tous les chapitres','b sec',function(){aller('#'+d.id)}));out.push(s);
  if(z.fin){var k=el('div','bloc');k.append(el('h2','','Corrections'));qs.forEach(function(x,i){
    var r=z.r[x.q.id],n=el('div','corr'),q=x.q;n.append(el('p','niv '+(r[0]?'n3':'n1'),(i+1)+'. '+(r[0]?'Juste':'À revoir')+' · '+x.c.titre),el('p','',q.t));
    if(!r[0]&&r[1]!=null)n.append(el('p','','Votre réponse : '+(q.c?q.c[r[1]][0]+'. '+q.c[r[1]][1]:r[1])));
    n.append(el('p','','Réponse : '+(q.c?q.c[0][0]:'\\('+q.v[0].replace(',','{,}')+'\\)')),el('p','mut',q.e));k.append(n)});out.push(k)}
  if(location.hash==='#quiz')history.replaceState(null,'','#resultat');
  vue.apply(null,out);
}
function afficher(){
  var h=decodeURIComponent(location.hash.slice(1));
  if(h==='quiz'&&E.quiz)return charger(E.quiz.id).then(quiz).catch(panne);
  if(cat.some(function(m){return m.id===h}))return charger(h).then(matiere).catch(panne);
  accueil();
}
fetch('donnees/catalogue.json?v='+V).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(c){cat=c;window.addEventListener('hashchange',afficher);afficher();
  /* Progression d'avant les badges : on les donne une fois, sans attendre l'ouverture de chaque matière. */
  if(!E.b){var ids=Object.keys(E.p).filter(function(i){return cat.some(function(m){return m.id===i})});if(ids.length)Promise.all(ids.map(function(i){return charger(i).then(badges)})).then(function(){garder();if(!location.hash)accueil()}).catch(function(){})}}).catch(panne);
})();
