/* Administration : ajouter ou supprimer un sujet. Tout passe par l'API de GitHub avec la clé de l'administrateur ;
   rien n'est secret dans ce fichier, et sans clé valable aucune modification n'est possible. */
(function(){
'use strict';
var DEPOT='diamanka/bac-s2-maths-senegal',BRANCHE='main',LISTE='depots/depots.json',MESSAGES='depots/messages-ia.json',COFFRE='abs-admin-coffre',MAX=20*1024*1024,PAUSE=15*60*1000;
var API='https://api.github.com/repos/'+DEPOT,cle=null,pages=[],minuteur,occupe=false;
var $=function(i){return document.getElementById(i)};
if(window.top!==window.self){document.body.textContent='';return}
function dire(t,genre){var m=$('message');m.textContent=t;m.className=genre||'';m.hidden=!t;if(t)m.scrollIntoView({block:'nearest'})}
function montrer(id){['installer','ouvrir','bureau'].forEach(function(x){$(x).hidden=x!==id})}
if(!/^(annalesdusenegal\.com|localhost|127\.0\.0\.1)$/.test(location.hostname)){dire('Ouvrez cette page sur annalesdusenegal.com/administration/','erreur');return}
if(!window.crypto||!crypto.subtle){dire('Ce navigateur est trop ancien pour cette page.','erreur');return}

/* --- Coffre : clé chiffrée par le mot de passe (PBKDF2 puis AES-GCM) --- */
function b64(o){var s='',a=new Uint8Array(o);for(var i=0;i<a.length;i+=32768)s+=String.fromCharCode.apply(null,a.subarray(i,i+32768));return btoa(s)}
function deb64(t){return Uint8Array.from(atob(t),function(c){return c.charCodeAt(0)})}
async function derive(mdp,sel){
  var base=await crypto.subtle.importKey('raw',new TextEncoder().encode(mdp),'PBKDF2',false,['deriveKey']);
  return crypto.subtle.deriveKey({name:'PBKDF2',hash:'SHA-256',salt:sel,iterations:600000},base,{name:'AES-GCM',length:256},false,['encrypt','decrypt']);
}
async function ranger(valeur,mdp){
  var sel=crypto.getRandomValues(new Uint8Array(16)),iv=crypto.getRandomValues(new Uint8Array(12));
  var c=await crypto.subtle.encrypt({name:'AES-GCM',iv:iv},await derive(mdp,sel),new TextEncoder().encode(valeur));
  localStorage.setItem(COFFRE,JSON.stringify({v:1,sel:b64(sel),iv:b64(iv),c:b64(c)}));
}
async function sortir(mdp){
  var o=JSON.parse(localStorage.getItem(COFFRE));
  return new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:deb64(o.iv)},await derive(mdp,deb64(o.sel)),deb64(o.c)));
}
function coffre(){try{return localStorage.getItem(COFFRE)}catch(e){return null}}

/* --- GitHub --- */
async function gh(chemin,methode,corps){
  var r=await fetch(API+chemin,{method:methode||'GET',cache:'no-store',headers:{Authorization:'Bearer '+cle,Accept:'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28'},body:corps?JSON.stringify(corps):undefined});
  if(!r.ok){var e=new Error('GitHub '+r.status);e.code=r.status;throw e}
  return r.json();
}
function expliquer(e){
  if(e.code===401)return 'La clé GitHub n’est plus valable. Faites-en une nouvelle (« Mot de passe oublié ou nouvelle clé »).';
  if(e.code===403||e.code===404)return 'La clé n’a pas le droit d’écrire sur le site. Vérifiez : dépôt bac-s2-maths-senegal, « Contents » sur « Read and write ».';
  if(e.code===409||e.code===422)return 'Le site a été modifié au même moment. Réessayez dans une minute.';
  if(e instanceof TypeError)return 'Pas de connexion. Rien n’a été modifié ; réessayez.';
  return e.message||'Une erreur est survenue. Rien n’a été modifié.';
}
async function etat(chemin){
  chemin=chemin||LISTE;
  var ref=await gh('/git/ref/heads/'+BRANCHE),sha=ref.object.sha,com=await gh('/git/commits/'+sha);
  var f=await gh('/contents/'+chemin+'?ref='+sha),d=JSON.parse(new TextDecoder().decode(deb64(f.content.replace(/\s/g,''))));
  if(!d||!Array.isArray(chemin===LISTE?d.depots:d.messages))throw new Error('La liste est illisible. Rien n’a été modifié.');
  return {sha:sha,arbre:com.tree.sha,liste:d};
}
/* Une seule modification pour le fichier et la liste ; jamais de passage en force. */
async function enregistrer(message,preparer,chemin){
  chemin=chemin||LISTE;
  for(var essai=0;;essai++){
    var s=await etat(chemin),entrees=preparer(s.liste);
    entrees.push({path:chemin,mode:'100644',type:'blob',content:JSON.stringify(s.liste,null,1)+'\n'});
    var a=await gh('/git/trees','POST',{base_tree:s.arbre,tree:entrees});
    var c=await gh('/git/commits','POST',{message:message,tree:a.sha,parents:[s.sha]});
    try{await gh('/git/refs/heads/'+BRANCHE,'PATCH',{sha:c.sha,force:false});return s.liste}
    catch(e){if((e.code!==422&&e.code!==409)||essai>=4)throw e;await new Promise(function(r){setTimeout(r,1500*(essai+1))})}
  }
}

/* --- Fichiers : PDF tel quel, ou photos réunies en un PDF --- */
function octets(t){return new TextEncoder().encode(t)}
async function photo(f){
  var img;
  try{img=await createImageBitmap(f,{imageOrientation:'from-image'})}catch(e){throw new Error('La photo « '+f.name+' » ne peut pas être lue. Enregistrez-la en JPEG ou en PDF.')}
  var k=Math.min(1,2000/Math.max(img.width,img.height)),c=document.createElement('canvas');
  c.width=Math.round(img.width*k);c.height=Math.round(img.height*k);
  var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);x.drawImage(img,0,0,c.width,c.height);
  var b=await new Promise(function(r){c.toBlob(r,'image/jpeg',.82)});
  return {w:c.width,h:c.height,d:new Uint8Array(await b.arrayBuffer())};
}
function pdfDePhotos(ph){
  var m=[],pos=0,dec=[];
  function met(x){var o=typeof x==='string'?octets(x):x;m.push(o);pos+=o.length}
  function objet(n,avant,flux){dec[n]=pos;met(n+' 0 obj\n'+avant);if(flux){met('\nstream\n');met(flux);met('\nendstream')}met('\nendobj\n')}
  met('%PDF-1.4\n%\u00e2\u00e3\n');
  objet(1,'<</Type/Catalog/Pages 2 0 R>>');
  objet(2,'<</Type/Pages/Count '+ph.length+'/Kids['+ph.map(function(_,i){return (3+3*i)+' 0 R'}).join(' ')+']>>');
  ph.forEach(function(p,i){
    var n=3+3*i,l=595,h=Math.round(595*p.h/p.w),t=octets('q '+l+' 0 0 '+h+' 0 0 cm /I Do Q');
    objet(n,'<</Type/Page/Parent 2 0 R/MediaBox[0 0 '+l+' '+h+']/Resources<</XObject<</I '+(n+1)+' 0 R>>>>/Contents '+(n+2)+' 0 R>>');
    objet(n+1,'<</Type/XObject/Subtype/Image/Width '+p.w+'/Height '+p.h+'/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length '+p.d.length+'>>',p.d);
    objet(n+2,'<</Length '+t.length+'>>',t);
  });
  var x=pos,nb=3+3*ph.length;
  met('xref\n0 '+nb+'\n0000000000 65535 f \n');
  for(var i=1;i<nb;i++)met(String(dec[i]).padStart(10,'0')+' 00000 n \n');
  met('trailer\n<</Size '+nb+'/Root 1 0 R>>\nstartxref\n'+x+'\n%%EOF\n');
  var r=new Uint8Array(pos),q=0;m.forEach(function(o){r.set(o,q);q+=o.length});return r;
}
async function preparerFichier(champ){
  var fs=[].slice.call($(champ).files);if(!fs.length)return null;
  var r,pdf=fs.filter(function(f){return /pdf$/i.test(f.type)||/\.pdf$/i.test(f.name)});
  if(pdf.length){
    if(fs.length>1)throw new Error('Choisissez un seul PDF, ou seulement des photos.');
    r=new Uint8Array(await fs[0].arrayBuffer());
    if(String.fromCharCode.apply(null,r.subarray(0,5))!=='%PDF-')throw new Error('Ce fichier n’est pas un vrai PDF.');
  }else{var ph=[];for(var i=0;i<fs.length;i++)ph.push(await photo(fs[i]));r=pdfDePhotos(ph)}
  if(r.length>MAX)throw new Error('Fichier trop lourd : 20 Mo au maximum.');
  return r;
}

/* --- Formulaire --- */
function option(v,t){var o=document.createElement('option');o.value=v;o.textContent=t;return o}
function rang(f){var i=['CFEE (CM2)','BFEM (Troisième)','Bac S1','Bac S2','Bac L’1','Bac L2'].indexOf(f);return f==='Concours'?99:i<0?50:i}
function familles(){
  var l=pages.map(function(p){return p.f}).filter(function(f,i,a){return a.indexOf(f)===i}).sort(function(a,b){return rang(a)-rang(b)||a.localeCompare(b,'fr')});
  $('famille').replaceChildren.apply($('famille'),l.map(function(f){return option(f,f)}));matieres();
}
function matieres(){
  var f=$('famille').value,l=pages.filter(function(p){return p.f===f}).sort(function(a,b){return a.n.localeCompare(b.n,'fr')});
  $('page').replaceChildren.apply($('page'),l.map(function(p){return option(p.p,p.n)}));
  $('l-page').firstChild.textContent=f==='Concours'?'Concours':'Matière';
  $('l-groupe').hidden=f==='Concours'||/^CFEE/.test(f);series();
}
function matiere(p){return p.split('/').slice(-2)[0]}
function series(){
  var p=$('page').value,f=$('famille').value,l=/^Bac/.test(f)?pages.filter(function(x){return /^Bac/.test(x.f)&&x.p!==p&&matiere(x.p)===matiere(p)}):[];
  $('aussi').hidden=!l.length;
  $('aussi-liste').replaceChildren.apply($('aussi-liste'),l.map(function(x){
    var a=document.createElement('label'),c=document.createElement('input');a.className='case';c.type='checkbox';c.value=x.p;a.append(c,' '+x.f.replace('Bac ',''));return a}));
}
function nomPage(p){var x=pages.find(function(y){return y.p===p});return x?x.f+', '+x.n:p}
function groupe(g){return {1:'1er groupe',2:'2e groupe',3:'remplacement, 1er groupe',4:'remplacement, 2e groupe'}[g]||''}
function demander(titre,texte,oui,danger){
  return new Promise(function(r){
    var d=$('confirmer'),rep=false;$('c-titre').textContent=titre;$('c-texte').textContent=texte;$('c-oui').textContent=oui;$('c-oui').className=danger?'danger':'';
    $('c-non').onclick=function(){d.close()};$('c-oui').onclick=function(){rep=true;d.close()};d.onclose=function(){r(rep)};d.showModal();
  });
}
async function travailler(bouton,f){
  if(occupe)return;occupe=true;bouton.disabled=true;
  try{await f()}catch(e){dire(expliquer(e),'erreur')}finally{occupe=false;bouton.disabled=false;veiller()}
}
/* Attendre que la page publique montre (ou ne montre plus) le dépôt. */
async function surveiller(page,id,present){
  for(var i=0;i<40;i++){
    await new Promise(function(r){setTimeout(r,15000)});
    try{var t=await(await fetch('../'+page.replace(/index\.html$/,'')+'?x='+Date.now(),{cache:'no-store'})).text();
      if(/ann-grid/.test(t)&&t.includes('data-depot="'+id+'"')===present){dire(present?'C’est en ligne sur le site.':'C’est retiré du site.','bien');return}}catch(e){}
  }
  dire('C’est bien enregistré, mais la mise en ligne prend plus de temps que d’habitude. Vérifiez un peu plus tard.');
}
$('f-ajout').addEventListener('submit',function(ev){
  ev.preventDefault();
  travailler($('publier'),async function(){
    dire('Préparation du fichier…');
    var sujet=await preparerFichier('sujet'),corrige=await preparerFichier('corrige');
    if(!sujet&&!corrige)throw new Error('Choisissez au moins un fichier.');
    var page=$('page').value,an=+$('annee').value,g=$('l-groupe').hidden?'':$('groupe').value;
    var toutes=[page].concat([].map.call($('aussi-liste').querySelectorAll('input:checked'),function(c){return c.value}));
    var id=Date.now().toString(36)+b64(crypto.getRandomValues(new Uint8Array(6))).toLowerCase().replace(/[^a-z0-9]/g,'').slice(0,6);
    var d={id:id,pages:toutes,annee:an,groupe:g,titre:$('titre').value.trim(),note:$('note').value.trim(),entete:$('entete').checked,ajoute:new Date().toISOString().slice(0,10)};
    var s=await etat(),double=s.liste.depots.some(function(x){return x.pages.indexOf(page)>=0&&x.annee===an&&x.groupe===g});
    dire('');
    if(!await demander('Publier ?',nomPage(page)+', '+an+(g?', '+groupe(g):'')+(toutes.length>1?' ('+toutes.length+' séries)':'')+'. '+(sujet&&corrige?'Sujet et corrigé.':sujet?'Sujet.':'Corrigé.')+(double?' Attention : vous avez déjà déposé un sujet pour cette année et ce groupe.':''),'Publier'))return;
    dire('Envoi en cours, gardez cette page ouverte…');
    var entrees=[],base='depots/fichiers/'+page.replace(/\/index\.html$/,'').replace(/^annales-par-serie\//,'').replace(/[^a-z0-9]+/g,'-')+'-'+an+(g?'-g'+g:'')+'-';
    async function joindre(nom,o){var b=await gh('/git/blobs','POST',{content:b64(o),encoding:'base64'});d[nom]=base+nom+'-'+id+'.pdf';entrees.push({path:d[nom],mode:'100644',type:'blob',sha:b.sha})}
    if(sujet)await joindre('sujet',sujet);
    if(corrige){await joindre('corrige',corrige);d.corrige_officiel=$('corrige-officiel').checked}
    await enregistrer('Dépôt administrateur : '+nomPage(page)+' '+an,function(l){l.depots.push(d);return entrees.slice()});
    ['sujet','corrige','titre','note'].forEach(function(x){$(x).value=''});['entete','corrige-officiel'].forEach(function(x){$(x).checked=false});
    dire('C’est enregistré. La mise en ligne prend quelques minutes ; je vous préviens ici.','bien');surveiller(page,id,true);
  });
});
async function lister(){
  var l=(await etat()).liste.depots.slice().reverse(),u=$('depots');u.replaceChildren();
  if(!l.length){var v=document.createElement('li');v.textContent='Aucun dépôt pour le moment.';u.append(v)}
  l.forEach(function(d){
    var li=document.createElement('li'),b=document.createElement('b'),t=document.createElement('span'),x=document.createElement('button');
    b.textContent=d.pages.map(nomPage).join(' ; ');
    t.textContent=[d.annee,groupe(d.groupe),d.titre,d.sujet&&d.corrige?'sujet et corrigé':d.sujet?'sujet':'corrigé','ajouté le '+String(d.ajoute||'').split('-').reverse().join('/')].filter(Boolean).join(' · ');
    x.type='button';x.className='supprimer';x.textContent='Supprimer';
    x.onclick=function(){travailler(x,async function(){
      if(!await demander('Supprimer ce dépôt ?',b.textContent+', '+d.annee+'. Les élèves ne le verront plus. Il reste dans l’historique de GitHub en cas d’erreur.','Supprimer',true))return;
      dire('Suppression en cours…');
      await enregistrer('Retrait administrateur : '+nomPage(d.pages[0])+' '+d.annee,function(liste){
        var e=liste.depots.find(function(y){return y.id===d.id});if(!e)throw new Error('Ce dépôt est déjà supprimé.');
        liste.depots=liste.depots.filter(function(y){return y.id!==d.id});
        return [e.sujet,e.corrige].filter(function(f){return typeof f==='string'&&/^depots\/fichiers\/[a-z0-9][a-z0-9._-]*\.pdf$/.test(f)}).map(function(f){return {path:f,mode:'100644',type:'blob',sha:null}});
      });
      li.remove();dire('C’est supprimé. Le site se met à jour dans quelques minutes ; je vous préviens ici.','bien');surveiller(d.pages[0],d.id,false);
    })};
    li.append(b,t,document.createElement('br'),x);u.append(li);
  });
}
/* --- Message aux IA (liste publique : depots/messages-ia.json) --- */
async function messages(){
  var l=(await etat(MESSAGES)).liste.messages.slice().reverse(),u=$('ia-liste');u.replaceChildren();
  if(!l.length){var v=document.createElement('li');v.textContent='Aucun message pour le moment.';u.append(v)}
  l.forEach(function(m){
    var li=document.createElement('li'),b=document.createElement('b'),t=document.createElement('span'),x=document.createElement('button');
    b.textContent=(m.etat==='fait'?'Fait':m.etat==='en-cours'?'En cours':'À faire')+(m.type==='signalement'?' · signalement':'')+' · '+String(m.date||'').split('-').reverse().join('/');
    t.textContent=String(m.texte||'')+(m.reponse?'\n\nRéponse : '+m.reponse:'');
    x.type='button';x.className='supprimer';x.textContent='Supprimer';
    x.onclick=function(){travailler(x,async function(){
      if(!await demander('Supprimer ce message ?','Les IA ne le verront plus dans la liste.','Supprimer',true))return;
      await enregistrer('Message aux IA retiré',function(d){d.messages=d.messages.filter(function(y){return y.id!==m.id});return []},MESSAGES);
      li.remove();dire('Message supprimé.','bien');
    })};
    li.append(b,t,document.createElement('br'),x);u.append(li);
  });
}
$('f-ia').addEventListener('submit',function(ev){
  ev.preventDefault();
  travailler($('ia-envoyer'),async function(){
    var t=$('ia-texte').value.trim();if(!t)throw new Error('Écrivez votre message.');
    if(/github_pat_|gh[pousr]_\w{20}|sk-[\w-]{20}/.test(t))throw new Error('Votre message contient une clé secrète. Retirez-la : cette liste est publique.');
    var m={id:Date.now().toString(36),date:new Date().toISOString().slice(0,10),type:$('ia-signal').checked?'signalement':'demande',etat:'a-faire',texte:t,reponse:''};
    dire('Envoi en cours…');
    await enregistrer('Message aux IA',function(d){d.messages.push(m);return []},MESSAGES);
    $('ia-texte').value='';$('ia-signal').checked=false;dire('C’est envoyé. Les IA le liront à leur prochain travail sur le site.','bien');await messages();
  });
});
function onglet(n){[['ajout','f-ajout'],['liste','liste'],['ia','ia']].forEach(function(x){$(x[1]).hidden=x[0]!==n;$('o-'+x[0]).setAttribute('aria-pressed',String(x[0]===n))})}
$('o-ajout').onclick=function(){onglet('ajout')};
$('o-liste').onclick=function(){onglet('liste');travailler(this,lister)};
$('o-ia').onclick=function(){onglet('ia');travailler(this,messages)};
$('famille').onchange=matieres;$('page').onchange=series;

/* --- Entrée et sortie --- */
function verrouiller(t){cle=null;clearTimeout(minuteur);['mdp','cle','mdp1','mdp2'].forEach(function(x){$(x).value=''});$('depots').replaceChildren();$('ia-liste').replaceChildren();montrer(coffre()?'ouvrir':'installer');dire(t||'')}
function veiller(){if(!cle)return;clearTimeout(minuteur);minuteur=setTimeout(function(){occupe?veiller():verrouiller('Page fermée après 15 minutes sans activité.')},PAUSE)}
['click','keydown','input'].forEach(function(e){document.addEventListener(e,veiller)});
$('fermer').onclick=function(){if(!occupe)verrouiller()};
async function entrer(){
  var r=await gh('');
  if(!r.permissions||!r.permissions.push){var e=new Error();e.code=403;throw e}
  pages=await(await fetch('pages.json',{cache:'no-store'})).json();familles();onglet('ajout');montrer('bureau');dire('');veiller();
}
$('f-cle').addEventListener('submit',function(ev){
  ev.preventDefault();
  travailler(ev.submitter||this.querySelector('button'),async function(){
    var k=$('cle').value.trim(),m=$('mdp1').value;
    if(!/^github_pat_\w{20,}$/.test(k))throw new Error('Ce n’est pas une clé limitée à un seul dépôt. Elle doit commencer par github_pat_.');
    if(m!==$('mdp2').value)throw new Error('Les deux mots de passe sont différents.');
    if(m.length<12)throw new Error('Le mot de passe doit avoir au moins 12 caractères.');
    dire('Vérification de la clé…');cle=k;
    try{await entrer();await ranger(k,m)}catch(e){cle=null;montrer('installer');throw e}
    ['cle','mdp1','mdp2'].forEach(function(x){$(x).value=''});
  });
});
$('f-ouvrir').addEventListener('submit',function(ev){
  ev.preventDefault();
  travailler(ev.submitter||this.querySelector('button'),async function(){
    dire('Ouverture…');
    try{cle=await sortir($('mdp').value)}catch(e){cle=null;throw new Error('Mot de passe incorrect.')}
    $('mdp').value='';
    try{await entrer()}catch(e){cle=null;throw e}
  });
});
$('oublier').onclick=async function(){if(await demander('Recommencer ?','La clé enregistrée sur cet appareil sera effacée. Il faudra en faire une nouvelle sur GitHub.','Effacer',true)){localStorage.removeItem(COFFRE);verrouiller()}};
$('annee').value=new Date().getFullYear();
verrouiller();
})();
