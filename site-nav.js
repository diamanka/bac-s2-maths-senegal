/* Marque du site sur les fiches, les exercices et les corrigés rédigés du collège et des concours : filigrane pâle et mention en bas,
   gardés à l'impression. Même règle que corrections/document.css pour le bac. Fonctionne aussi dans le lecteur intégré. */
(function(){
  var chemin=location.pathname,cours=/\/(fiches|exercices)\/(.*\/)?[^\/]+$/.test(chemin)&&!/\/(index|statistiques)(\.html)?$/.test(chemin);
  if(!cours&&!/\/(college|concours)\/.*\/corriges\/.+/.test(chemin))return;
  function poser(){
    var main=document.querySelector('main');if(!main||main.querySelector('.marque-site'))return;
    var st=document.createElement('style');
    st.textContent='main{position:relative}.marque-fond{position:absolute;inset:0;z-index:2;pointer-events:none;background:url("data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20width=%22560%22%20height=%221100%22%3E%3Cg%20transform=%22rotate%28-28%20280%20550%29%22%20font-family=%22Arial%2Csans-serif%22%20font-weight=%22700%22%20text-anchor=%22middle%22%20fill=%22%234f78b3%22%20fill-opacity=%22.13%22%3E%3Ctext%20x=%22280%22%20y=%22550%22%20font-size=%2240%22%3EAnnales%20du%20S%C3%A9n%C3%A9gal%3C/text%3E%3Ctext%20x=%22280%22%20y=%22580%22%20font-size=%2220%22%3Eannalesdusenegal.com%3C/text%3E%3C/g%3E%3C/svg%3E") center top/min(560px,100%) 1100px repeat-y;-webkit-print-color-adjust:exact;print-color-adjust:exact}.marque-site{margin:1.2rem 0 .2rem;text-align:center;font:600 11px/1.3 system-ui,sans-serif;opacity:.75;direction:ltr}';
    document.head.appendChild(st);
    var p=document.createElement('p');p.className='marque-site';p.textContent=/officiel/i.test(location.pathname)?'Annales du Sénégal · annalesdusenegal.com':cours?'Gratuit sur annalesdusenegal.com · Ne doit pas être vendu':'Gratuit sur annalesdusenegal.com · Ce corrigé ne doit pas être vendu';
    var f=document.createElement('div');f.className='marque-fond';f.setAttribute('aria-hidden','true');
    main.appendChild(p);main.appendChild(f);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',poser);else poser();
})();
/* Barre des niveaux commune : Accueil · Collège · Lycée · Concours · Liens utiles · Contact.
   Harmonisation avec la page d'accueil (Grok, 25/12/2026).
   - Complète une barre .lvl existante (ajoute Liens utiles et Contact, complète le sous-menu Concours et rattache le CFEE au Collège).
   - Insère la barre en haut des pages qui n'en ont pas (pages chargées avec site-nav.js au déploiement).
   - Ajoute le pied de page commun (texte, crédit, liens et réseaux) sur toutes les pages.
   - Ne s'exécute pas dans un lecteur intégré ni sur une redirection ; exception : aperçu responsive de contrôle du site. */
(function(){
var self=document.currentScript;
var src=self?self.getAttribute("src")||"":"";
var prefix=src.replace(/site-nav\.js.*$/,"");
if(!self){var all=document.querySelectorAll('script[src*="site-nav.js"]');if(all.length)prefix=(all[all.length-1].getAttribute("src")||"").replace(/site-nav\.js.*$/,"")}
var framed=false;try{framed=window.self!==window.top}catch(e){framed=true}
// Uniquement le cadre de contrôle responsive du site : reproduire le vrai menu,
// sa cale et le pied de page, y compris après un clic interne dans l'aperçu.
// Les lecteurs de sujets/corrigés et les cadres externes restent inchangés.
var qaFrame=false;
if(framed){try{
 var parentUrl=window.parent.location,frame=window.frameElement;
 qaFrame=parentUrl.origin===location.origin&&/\/tools\/qa-mobile(?:\.html)?\/?$/.test(parentUrl.pathname)&&!!frame&&frame.id==="preview";
}catch(e){qaFrame=false}}
var redir=!!document.querySelector('meta[http-equiv="refresh" i]');
var CONCOURS=[["crem/","CREM"],["concours-general/","Concours général"],["fastef/","FASTEF"],["sante/","Santé"],["douanes/","Douanes"],["police/","Police"],["gendarmerie/","Gendarmerie"],["armee/","Armée"],["ecoles-militaires/","Écoles militaires (6e)"],["ensa/","ENSA Thiès"],["esp/","ESP Dakar"],["cnft/","Eaux et forêts (CNFT)"],["lsed/","Lycée de Diourbel"],["ept/","EPT Thiès"],["esea/","ESEA (ex-ENEA)"],["esmt/","ESMT Dakar"],["ipsl/","IPSL Saint-Louis"],["ena/","ENA"],["greffe/","Greffe et magistrature"],["liens-externes/","Liens externes"]];
function el(html){var d=document.createElement("div");d.innerHTML=html;return d.firstChild}
var COLLEGE=[["cfee/","CM2 – CFEE – Entrée en 6e"],["sixieme/","Sixième"],["cinquieme/","Cinquième"],["quatrieme/","Quatrième"],["bfem/","Troisième – BFEM"]];
function collegeSub(){return COLLEGE.map(function(c){return '<a href="'+prefix+'college/'+c[0]+'">'+c[1]+'</a>'}).join("")}
function concoursSub(){return CONCOURS.map(function(c){return '<a href="'+prefix+'concours/'+c[0]+'">'+c[1]+'</a>'}).join("")}
function buildNav(){
 return el('<nav class="lvl" aria-label="Niveaux"><ul>'
 +'<li><a class="l" href="'+prefix+'index.html">Accueil</a></li>'
 +'<li class="has"><a class="l" href="'+prefix+'college/">Collège</a><div class="sub">'+collegeSub()+'</div></li>'
 +'<li class="has"><a class="l" href="'+prefix+'lycee/">Lycée</a><div class="sub"><a href="'+prefix+'lycee/seconde/">Seconde</a><a href="'+prefix+'lycee/premiere/">Première</a><a href="'+prefix+'bac.html">Terminale – BAC</a></div></li>'
 +'<li class="has"><a class="l" href="'+prefix+'concours/">Concours</a><div class="sub">'+concoursSub()+'</div></li>'
 +'<li><a class="l" href="'+prefix+'simulation/">Simulation</a></li>'
 +'<li><a class="l" href="'+prefix+'universites/">Liens utiles</a></li>'
 +'<li><a class="l" href="'+prefix+'contact/">Contact</a></li>'
 +'</ul></nav>');
}
function pathOf(a){try{return new URL(a.getAttribute("href"),location.href).pathname}catch(e){return ""}}
function rootPath(){try{return new URL(prefix||"./",location.href).pathname}catch(e){return "/"}}
function markCurrent(nav){
 var root=rootPath(),here=location.pathname,rel=here.indexOf(root)===0?here.slice(root.length):here;
 var top=null,cf=/^(college|concours)\/cfee\//.test(rel);
 if(rel===""||rel==="index.html")top="index.html";
 else if(cf||/^(college)\//.test(rel))top="college/";
 else if(/^(lycee)\//.test(rel)||rel==="bac.html")top="lycee/";
 else if(/^concours\//.test(rel))top="concours/";
 else if(/^universites\//.test(rel))top="universites/";
 else if(/^contact\//.test(rel))top="contact/";
 else if(/^simulation\//.test(rel))top="simulation/";
 if(!top)return;
 var links=nav.querySelectorAll("ul>li>a.l");
 var already=nav.querySelector('ul>li>a.l[aria-current="page"]');
 if(already){if(cf&&(already.textContent||"").trim()!=="Collège")already.removeAttribute("aria-current");else return;}
 for(var i=0;i<links.length;i++){
  var p=pathOf(links[i]);
  var r=p.indexOf(root)===0?p.slice(root.length):p;
  if(r===top||(top==="index.html"&&r==="")){links[i].setAttribute("aria-current","page");break}
 }
}
function complete(nav){
 var ul=nav.querySelector("ul");if(!ul)return;
 var tops=ul.querySelectorAll(":scope>li>a.l");
 var hasLiens=false,hasContact=false,liensLi=null,hasSimulation=false,concoursLi=null,collegeLi=null;
 for(var i=0;i<tops.length;i++){
  var t=(tops[i].textContent||"").trim();
  if(t==="Liens utiles"||t==="Universités"){hasLiens=true;liensLi=tops[i].parentNode}
  if(t==="Simulation")hasSimulation=true;
  if(t==="Contact")hasContact=true;
  if(t==="Concours")concoursLi=tops[i].parentNode;
  if(t==="Collège")collegeLi=tops[i].parentNode;
 }
 if(collegeLi){
  var csub=collegeLi.querySelector(".sub");
  if(csub){COLLEGE.forEach(function(c){var target=prefix+"college/"+c[0],p=new URL(target,location.href).pathname;var existing=Array.from(csub.querySelectorAll("a")).find(function(a){return pathOf(a).replace(/index\.html$/,"")===p});if(!existing){existing=document.createElement("a");existing.href=target}existing.textContent=c[1];csub.appendChild(existing)})}
 }
 if(concoursLi){
  var sub=concoursLi.querySelector(".sub");
  if(sub){
   // Le CFEE est désormais rattaché au Collège ; retirer le lien historique des menus préexistants.
   Array.from(sub.querySelectorAll("a")).forEach(function(a){var p=pathOf(a).replace(/index\.html$/,"");if(/\/(?:concours|college)\/cfee\/$/.test(p))a.remove()});
   var present={};
   sub.querySelectorAll("a").forEach(function(a){var p=pathOf(a).replace(/index\.html$/,"");present[p]=true});
   CONCOURS.forEach(function(c){
    var target=prefix+"concours/"+c[0];
    var p;try{p=new URL(target,location.href).pathname}catch(e){return}
    if(!present[p]){var a=document.createElement("a");a.href=target;a.textContent=c[1];sub.appendChild(a)}
   });
  }
 }
 if(!hasSimulation)ul.insertBefore(el('<li><a class="l" href="'+prefix+'simulation/">Simulation</a></li>'),liensLi||(concoursLi&&concoursLi.nextSibling));
 if(!hasLiens)ul.appendChild(el('<li><a class="l" href="'+prefix+'universites/">Liens utiles</a></li>'));
 if(!hasContact)ul.appendChild(el('<li><a class="l" href="'+prefix+'contact/">Contact</a></li>'));
}
var PIED="Annales du Sénégal · CFEE, BFEM, BAC et Concours : sujets, corrigés, fiches et exercices.";
var PIED_ANCIEN="Annales du Sénégal · CFEE, BFEM, bac et concours : sujets, corrigés, fiches et exercices.";
var CREDIT="Créé par Ousmane Diamanka, Ingénieur en Data Science et Robotique";
var COPYRIGHT="© 2026 Annales du Sénégal";
var NOTICE="Site indépendant, non affilié au ministère de l'Éducation nationale.";
/* Numéro WhatsApp international, chiffres uniquement, indicatif pays inclus, sans + ni espaces.
   Laisser vide pour masquer le lien WhatsApp du pied de page. */
var WHATSAPP_NUMERO="33602197367";
/* Adresse e-mail publique du site. Laisser vide pour masquer l'icône Gmail. */
var CONTACT_EMAIL="annalessenegal@gmail.com";
var ICONES={
 facebook:'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#1877F2" d="M24 12.07C24 5.41 18.63 0 12 0S0 5.41 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.79-4.7 4.53-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.95.93-1.95 1.89v2.26h3.32l-.53 3.49h-2.79V24C19.61 23.1 24 18.1 24 12.07z"/></svg>',
 youtube:'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#FF0000" d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31.5 31.5 0 0 0 0 12a31.5 31.5 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31.5 31.5 0 0 0 24 12a31.5 31.5 0 0 0-.5-5.8z"/><path fill="#fff" d="M9.6 15.6V8.4L15.8 12z"/></svg>',
 tiktok:'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#25F4EE" d="M14.2 3.1h2.3c.3 1.8 1.4 3.3 3.1 4.1v2.4a6.7 6.7 0 0 1-3-.9v6.3A5.9 5.9 0 1 1 8.8 9.2v2.5a3.4 3.4 0 1 0 2.4 3.3V3.1z"/><path fill="#FE2C55" d="M15.1 2.4h2.3c.3 1.8 1.4 3.3 3.1 4.1v2.4a6.7 6.7 0 0 1-3-.9v6.3A5.9 5.9 0 1 1 9.7 8.5V11a3.4 3.4 0 1 0 2.4 3.3V2.4z"/><path fill="#111111" d="M14.6 2.7h2.3c.3 1.8 1.4 3.3 3.1 4.1v2.4a6.7 6.7 0 0 1-3-.9v6.3A5.9 5.9 0 1 1 9.2 8.8v2.5a3.4 3.4 0 1 0 2.4 3.3V2.7z"/></svg>',
 whatsapp:'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#25D366" d="M12 2a9.9 9.9 0 0 0-8.5 14.9L2 22l5.2-1.4A9.9 9.9 0 1 0 12 2z"/><path fill="#fff" d="M17.5 14.4c-.3-.1-1.8-.9-2-.1s-.5.1-.7.1-.4-.1-.7-.3a8.2 8.2 0 0 1-2.4-1.5 8.8 8.8 0 0 1-1.6-2c-.2-.3 0-.5.1-.6l.5-.6c.1-.2.2-.3.3-.5s0-.4 0-.5-.7-1.6-.9-2.2-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4s-1 1-1 2.4 1 2.8 1.2 3 .2.3 2 3.1a11 11 0 0 0 4.4 3.3c.6.2 1.1.4 1.5.5.6.2 1.2.2 1.6.1.5-.1 1.8-.7 2-1.4s.2-1.3.2-1.4-.3-.2-.6-.4z"/></svg>',
 gmail:'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="#4285F4" d="M1.6 6.4v11.2c0 1 .8 1.8 1.8 1.8H6V10.2L1.6 6.4z"/><path fill="#34A853" d="M22.4 6.4v11.2c0 1-.8 1.8-1.8 1.8H18V10.2l4.4-3.8z"/><path fill="#FBBC04" d="M6 19.4h12V10.8L12 15.1 6 10.8v8.6z"/><path fill="#EA4335" d="M22.4 6.4 12 13.7 1.6 6.4 3.4 4.6h17.2l1.8 1.8z"/><path fill="#C5221F" d="M1.6 6.4 12 13.7l1.7-1.2L3.4 4.6 1.6 6.4z"/></svg>'
};
function reseauxSuivre(){
 return [
  ["Facebook","https://www.facebook.com/profile.php?id=61598052574688","Annales du Sénégal sur Facebook",ICONES.facebook,true],
  ["YouTube","https://www.youtube.com/@annalesdusenegal","Annales du Sénégal sur YouTube",ICONES.youtube,true],
  ["TikTok","https://www.tiktok.com/@annalesdusenegal","Annales du Sénégal sur TikTok",ICONES.tiktok,true]
 ];
}
function reseauxContact(){
 var liens=[];
 var mail=String(CONTACT_EMAIL||"").trim();
 if(mail)liens.push(["Gmail","mailto:"+mail,"Écrire à Annales du Sénégal par Gmail",ICONES.gmail,false]);
 var tel=String(WHATSAPP_NUMERO||"").replace(/\D/g,"");
 if(tel)liens.push(["WhatsApp","https://wa.me/"+tel,"Écrire à Annales du Sénégal sur WhatsApp",ICONES.whatsapp,true]);
 return liens;
}
function majLibellePied(racine){
 var marche=document.createTreeWalker(racine,NodeFilter.SHOW_TEXT,null),n;
 while((n=marche.nextNode())){
  if(n.nodeValue&&n.nodeValue.indexOf(PIED_ANCIEN)!==-1)n.nodeValue=n.nodeValue.split(PIED_ANCIEN).join(PIED);
 }
}
function noeudDescription(host){
 var enfants=host.childNodes,i,n,txt;
 for(i=0;i<enfants.length;i++){
  n=enfants[i];
  txt=(n.textContent||"").replace(/\s+/g," ");
  if(txt.indexOf("Annales du Sénégal ·")!==-1)return n;
 }
 return null;
}
function ajouterCredit(host,f){
 if((f.textContent||"").indexOf(CREDIT)!==-1)return;
 var cred=document.createElement("div");
 cred.className="foot-credit";
 cred.textContent=CREDIT;
 var desc=noeudDescription(host);
 if(desc&&desc.parentNode===host)host.insertBefore(cred,desc.nextSibling);
 else{
  host.appendChild(cred);
 }
}
function lienPied(x){
 var a=document.createElement("a");
 a.href=x[1];
 if(x[4]){a.target="_blank";a.rel="noopener"}
 a.setAttribute("aria-label",x[2]);
 a.innerHTML=x[3]+'<span>'+x[0]+"</span>";
 return a;
}
function groupePied(titre,liens){
 if(!liens.length)return null;
 var box=document.createElement("div");
 box.className="foot-social-groupe";
 var p=document.createElement("p");
 p.className="foot-social-titre";
 p.id="foot-social-"+titre.replace(/[^a-z0-9]+/gi,"-").toLowerCase();
 p.textContent=titre;
 var nav=document.createElement("nav");
 nav.setAttribute("aria-labelledby",p.id);
 liens.forEach(function(x){nav.appendChild(lienPied(x))});
 box.appendChild(p);box.appendChild(nav);
 return box;
}
function ajouterReseaux(host){
 if(host.querySelector(".foot-social")||document.querySelector("footer .foot-social"))return;
 var wrap=document.createElement("div");
 wrap.className="foot-social";
 var suivre=groupePied("Nous suivre sur les réseaux sociaux",reseauxSuivre());
 var contact=groupePied("Nous contacter pour toute suggestion, amélioration ou erreur",reseauxContact());
 if(suivre)wrap.appendChild(suivre);
 if(contact)wrap.appendChild(contact);
 if(wrap.childNodes.length){
  var avant=host.querySelector(":scope > .foot-legal, :scope > .foot-copy, :scope > .foot-note, :scope > .foot-extra");
  if(avant)host.insertBefore(wrap,avant);else host.appendChild(wrap);
 }
}
function urlSite(){
 try{return new URL(prefix||"./",location.href).href}catch(e){return location.origin+"/"}
}
function confirmerCopie(btn,ok){
 var avant=btn.getAttribute("data-label")||btn.textContent;
 btn.setAttribute("data-label",avant);
 btn.textContent=ok?"Lien copié":"Copie impossible";
 setTimeout(function(){btn.textContent=avant},2200);
}
function partagerSite(btn){
 var url=urlSite();
 if(navigator.share){
  navigator.share({title:"Annales du Sénégal",url:url}).catch(function(){});
  return;
 }
 if(navigator.clipboard&&navigator.clipboard.writeText){
  navigator.clipboard.writeText(url).then(function(){confirmerCopie(btn,true)},function(){confirmerCopie(btn,false)});
  return;
 }
 try{
  var champ=document.createElement("textarea");
  champ.value=url;champ.setAttribute("readonly","");champ.style.position="fixed";champ.style.left="-9999px";
  document.body.appendChild(champ);champ.select();
  confirmerCopie(btn,document.execCommand("copy"));
  document.body.removeChild(champ);
 }catch(e){confirmerCopie(btn,false)}
}
function ajouterMentions(host,f){
 var texte=f.textContent||"";
 if(texte.indexOf(NOTICE)===-1){
  var note=document.createElement("p");
  note.className="foot-note";
  note.textContent=NOTICE;
  var avantNote=host.querySelector(":scope > .foot-legal, :scope > .foot-copy");
  if(avantNote)host.insertBefore(note,avantNote);else host.appendChild(note);
 }
 if(!f.querySelector(".foot-extra")){
  var extra=document.createElement("div");
  extra.className="foot-extra";
  if(texte.indexOf("Partager le site")===-1){
   var share=document.createElement("button");
   share.type="button";
   share.className="foot-share";
   share.textContent="Partager le site";
   share.addEventListener("click",function(){partagerSite(share)});
   extra.appendChild(share);
  }
  if(texte.indexOf("Installer l’application")===-1){
   var inst=document.createElement("a");
   inst.className="foot-install";
   inst.href=prefix+"contact/#installation";
   inst.textContent="Installer l’application";
   extra.appendChild(inst);
  }
  if(texte.indexOf("Mentions légales")===-1){
   var legal=document.createElement("a");
   legal.className="foot-legal";
   legal.href=prefix+"mentions-legales/";
   legal.textContent="Mentions légales";
   extra.appendChild(legal);
  }
  if(texte.indexOf("Confidentialité")===-1){
   var priv=document.createElement("a");
   priv.className="foot-privacy";
   priv.href=prefix+"confidentialite/";
   priv.textContent="Confidentialité";
   extra.appendChild(priv);
  }
  if(extra.childNodes.length){
   var avantExtra=host.querySelector(":scope > .foot-legal, :scope > .foot-copy");
   if(avantExtra)host.insertBefore(extra,avantExtra);else host.appendChild(extra);
  }
 }
 if(texte.indexOf(COPYRIGHT)===-1){
  var c=document.createElement("div");
  c.className="foot-copy";
  c.textContent=COPYRIGHT;
  host.appendChild(c);
 }
}
function footer(){
 /* Pied commun sur toutes les pages (demande d'Ousmane, 26/12/2026) : ajouté sous les mentions propres à la page, jamais à leur place. */
 var tous=document.querySelectorAll("footer"),f=tous[tous.length-1],texte=f?(f.textContent||"").replace(/\s+/g," "):"";
 var commun=f&&texte.indexOf("Annales du Sénégal ·")!==-1;
 if(!f||!commun&&f.closest("main,article,section,dialog,details")){f=document.createElement("footer");f.className="lvl-pied";document.body.appendChild(f)}
 var host=f.querySelector(":scope>.wrap")||f;
 majLibellePied(f);
 texte=(f.textContent||"").replace(/\s+/g," ");
 commun=texte.indexOf("Annales du Sénégal ·")!==-1;
 if(!commun){var t=document.createElement("div");t.className="lvl-pied-texte";t.textContent=PIED;host.appendChild(t)}
 /* Pas de rappel du menu dans le pied (demande d'Ousmane, 28/12/2026) : le menu du haut suffit. */
 f.querySelectorAll(".foot-links").forEach(function(x){x.remove()});
 ajouterCredit(host,f);
 ajouterReseaux(host);
 ajouterMentions(host,f);
 f.classList.add("lvl-foot");
}
function bind(nav){
 /* Les liens des niveaux restent de vrais liens. Le premier tap ouvre le
    sous-menu Lycée/Concours ; le second navigue. Collège a son bouton dédié. */
 function coarse(){return !!(window.matchMedia&&matchMedia("(hover:none), (pointer:coarse)").matches)}
 function isTouchTap(e){
  var pt=e&&e.pointerType;
  if(pt==="touch"||pt==="pen")return true;
  return coarse();
 }
 var groups=Array.from(nav.querySelectorAll("li.has")).filter(function(li){return li.querySelector(":scope>.sub")});
 function control(li){return li.querySelector(":scope>.college-toggle")||li.querySelector(":scope>a.l")}
 function shown(li){var sub=li.querySelector(":scope>.sub");return !!sub&&getComputedStyle(sub).display!=="none"}
 function sync(li){var a=control(li);if(a)a.setAttribute("aria-expanded",shown(li)?"true":"false")}
 function syncAll(){groups.forEach(sync)}
 function setOpen(li,on){
  if(on)li.classList.remove("lvl-dismissed");
  li.classList.toggle("open",on);
  sync(li);
 }
 function closeAll(except){groups.forEach(function(li){if(li!==except)setOpen(li,false)})}
 function dismiss(li,restore){
  var a=control(li);
  if(restore&&a){try{a.focus({preventScroll:true})}catch(e){a.focus()}}
  li.classList.remove("open");
  li.classList.add("lvl-dismissed");
  sync(li);
 }
 groups.forEach(function(li,i){
  var a=li.querySelector(":scope>a.l"),sub=li.querySelector(":scope>.sub");
  if(!a)return;
  var name=(a.textContent||"").replace(/▾/g,"").trim();
  if(!sub.id){var id=name==="Collège"?"lvl-college-classes":"lvl-sub-"+i;while(document.getElementById(id))id+="x";sub.id=id}
  if(name==="Collège"){
   li.classList.add("college-split");
   var btn=document.createElement("button");btn.type="button";btn.className="college-toggle";btn.textContent="▾";
   btn.setAttribute("aria-label","Afficher les classes du collège");btn.setAttribute("aria-controls",sub.id);
   a.after(btn);
   btn.addEventListener("click",function(){var on=!li.classList.contains("open");closeAll(li);if(on)setOpen(li,true);else dismiss(li,false)});
  }else{
   // Sous-menu de liens, pas un widget ARIA menu.
   a.removeAttribute("aria-haspopup");
   a.setAttribute("aria-controls",sub.id);
   a.addEventListener("click",function(e){
    if(!isTouchTap(e))return;
    if(!li.classList.contains("open")){e.preventDefault();closeAll(li);setOpen(li,true)}
   });
  }
  // CSS affiche aussi au survol ou à focus-within. Annoncer la visibilité réelle.
  li.addEventListener("focusin",function(e){
   if(!li.contains(e.relatedTarget))li.classList.remove("lvl-dismissed");
   sync(li);
  });
  li.addEventListener("focusout",function(){requestAnimationFrame(syncAll)});
  li.addEventListener("pointerenter",function(e){
   if(e.pointerType==="mouse"&&!coarse())li.classList.remove("lvl-dismissed");
   sync(li);
  });
  li.addEventListener("pointerleave",function(){requestAnimationFrame(syncAll)});
  li.addEventListener("keydown",function(e){
   if(e.key!=="ArrowDown"||e.target!==control(li)||e.ctrlKey||e.altKey||e.shiftKey||e.metaKey)return;
   var first=sub.querySelector("a[href]");if(!first)return;
   e.preventDefault();closeAll(li);setOpen(li,true);first.focus();sync(li);
  });
 });
 document.addEventListener("click",function(e){if(!nav.contains(e.target))closeAll()});
 document.addEventListener("pointerdown",function(e){if(!nav.contains(e.target))closeAll()},true);
 document.addEventListener("keydown",function(e){
  if(e.key!=="Escape")return;
  var active=document.activeElement,handled=false;
  groups.forEach(function(li){if(shown(li)){var inside=li.contains(active);dismiss(li,inside);handled=handled||inside}else setOpen(li,false)});
  if(handled)e.preventDefault();
 });
 syncAll();
}
function backToTop(){
 if(document.querySelector(".lvl-top"))return;
 var btn=document.createElement("button");
 btn.type="button";btn.className="lvl-top";
 btn.setAttribute("aria-label","Retour en haut");btn.title="Retour en haut";
 btn.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
 document.body.appendChild(btn);
 var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)");
 var small=window.matchMedia&&matchMedia("(max-width:420px)");
 function place(){
  var base=small&&small.matches?8:14,b=base;
  var pills=document.querySelectorAll(".nav-pills,.home-pill");
  for(var i=0;i<pills.length;i++){
   var e=pills[i];
   if(e.classList.contains("home-pill")&&e.closest(".nav-pills"))continue;
   var cs=getComputedStyle(e);
   if(cs.position!=="fixed"||cs.display==="none"||cs.visibility==="hidden")continue;
   var r=e.getBoundingClientRect();
   if(r.width<=0||r.height<=0)continue;
   // Seulement les éléments flottants du bas de l'écran, côté droit.
   if(r.top<window.innerHeight*0.5||r.right<window.innerWidth*0.5)continue;
   b=Math.max(b,Math.round(window.innerHeight-r.top)+10);
  }
  btn.style.setProperty("--lvl-top-b",b+"px");
 }
 function update(){
  var show=window.scrollY>360;
  if(show&&!btn.classList.contains("is-visible"))place();
  btn.classList.toggle("is-visible",show);
  if(show)btn.removeAttribute("tabindex");else{if(document.activeElement===btn)btn.blur();btn.setAttribute("tabindex","-1")}
  btn.setAttribute("aria-hidden",show?"false":"true");
 }
 btn.addEventListener("click",function(){
  var smooth=!(reduce&&reduce.matches);
  try{window.scrollTo({top:0,left:0,behavior:smooth?"smooth":"instant"})}catch(e){var h=document.documentElement,pv=h.style.scrollBehavior;if(!smooth)h.style.scrollBehavior="auto";window.scrollTo(0,0);if(!smooth)h.style.scrollBehavior=pv}
  var nav=document.querySelector("nav.lvl a.l");
  if(nav){try{nav.focus({preventScroll:true})}catch(e){}}
 });
 var ticking=false;
 window.addEventListener("scroll",function(){if(ticking)return;ticking=true;requestAnimationFrame(function(){ticking=false;update()})},{passive:true});
 window.addEventListener("resize",function(){place();update()});
 // Les pastilles « ← Accueil » peuvent être ajoutées après coup par d'autres scripts.
 if(window.MutationObserver)new MutationObserver(function(){if(btn.classList.contains("is-visible"))place()}).observe(document.body,{childList:true,subtree:false});
 setTimeout(place,800);
 update();
}
/* Raccourci de navigation : éviter de reparcourir le menu sur chaque page.
   Ne pas modifier le fragment (onglets, quiz et liens directs s'en servent). */
function skipToContent(){
 if(document.querySelector(".lvl-skip"))return;
 var landmarks=document.querySelectorAll('main,[role="main"]');
 if(landmarks.length!==1)return;
 var main=landmarks[0];
 if(main.closest('[hidden],[inert],[aria-hidden="true"]')||!main.getClientRects().length)return;
 var mainId=main.id;
 if(mainId){
  // Conserver l'identifiant et ne pas doubler un raccourci existant.
  if(Array.from(document.querySelectorAll('[id]')).filter(function(x){return x.id===mainId}).length!==1)return;
  var old=Array.from(document.querySelectorAll('a[href^="#"]')).some(function(a){
   return !main.contains(a)&&a.getAttribute("href")==="#"+mainId&&
     /(?:aller|accéder|passer|sauter).*contenu|skip.*content/i.test(a.textContent+" "+(a.getAttribute("aria-label")||""));
  });
  if(old)return;
 }else{
  mainId="annales-contenu";while(document.getElementById(mainId))mainId+="x";
  main.id=mainId;
 }
 if(!main.hasAttribute("tabindex"))main.setAttribute("tabindex","-1");
 var link=document.createElement("a");
 link.className="lvl-skip";link.href="#"+encodeURIComponent(mainId);
 link.textContent="Aller directement au contenu";
 link.addEventListener("click",function(e){
  e.preventDefault();
  try{main.focus({preventScroll:true})}catch(x){main.focus()}
  try{main.scrollIntoView({block:"start",behavior:"instant"})}catch(x){main.scrollIntoView(true)}
 });
 document.body.insertBefore(link,document.body.firstChild);
}
function run(){
 if((framed&&!qaFrame)||redir)return;
 var nav=document.querySelector("nav.lvl");
 if(!nav){
  if(!document.body)return;
  nav=buildNav();
  nav.setAttribute("data-lvl-injected","");
  document.body.insertBefore(nav,document.body.firstChild);
  markCurrent(nav);
 }else{
  complete(nav);
  markCurrent(nav);
 }
 bind(nav);
 footer();
 // Hauteur du bandeau figé, pour caler les en-têtes de page déjà figés juste dessous.
 var root=document.documentElement;
 root.classList.add("lvl-on");
 /* « top » ne sert qu'aux en-têtes figés : sur un en-tête relatif, il le poussait par-dessus le contenu (Lycée, Première, BFEM). */
 document.querySelectorAll("header").forEach(function(h){if(getComputedStyle(h).position==="relative")h.style.top="0"});
 var spacer=document.querySelector(".lvl-spacer");
 if(!spacer){spacer=document.createElement("div");spacer.className="lvl-spacer";spacer.setAttribute("aria-hidden","true");nav.parentNode.insertBefore(spacer,nav.nextSibling)}
 var setH=function(){var h=nav.offsetHeight;root.style.setProperty("--lvl-h",h+"px");spacer.style.height=h+"px"};
 setH();
 skipToContent();
 if(window.ResizeObserver)new ResizeObserver(setH).observe(nav);else window.addEventListener("resize",setH);
 backToTop();
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",run);else run();
})();

/* Accessibilité des catalogues de matières du lycée : le contrôleur inline
   conserve la sélection, les panneaux et le fragment d'URL. */
(() => {
  const script = document.currentScript;
  if (!script || !script.src) return;
  const root = new URL('./lycee/', script.src).pathname;
  if (!location.pathname.startsWith(root) ||
      !/^(seconde|premiere)\/[^/]+\/[^/]+\/(?:index(?:\.html)?)?$/.test(location.pathname.slice(root.length))) return;
  const bars = document.querySelectorAll('main .tabs[role="tablist"]');
  if (bars.length !== 1) return;
  const bar = bars[0];
  const tabs = Array.from(bar.children);
  const keys = ['fiches','exercices'];
  if (tabs.length !== keys.length || tabs.some((b,i) =>
      !b.matches('button[role="tab"]') || b.id !== 't-'+keys[i] ||
      b.getAttribute('aria-controls') !== keys[i])) return;
  const panels = keys.map(k => document.getElementById(k));
  if (panels.some((p,i) => !p || p.parentElement !== bar.parentElement ||
      !p.matches('section.panel[role="tabpanel"]') ||
      p.getAttribute('aria-labelledby') !== tabs[i].id ||
      document.getElementById(tabs[i].id) !== tabs[i])) return;
  const current = tabs.filter(b => b.getAttribute('aria-selected') === 'true');
  if (current.length !== 1 || panels.some((p,i) => p.hidden === (tabs[i] === current[0]))) return;
  const sync = () => tabs.forEach(b => {
    b.tabIndex = b.getAttribute('aria-selected') === 'true' ? 0 : -1;
  });
  panels.forEach(p => { p.tabIndex = 0; });
  sync();
  bar.addEventListener('click', e => {
    if (tabs.includes(e.target.closest('[role="tab"]'))) sync();
  });
  bar.addEventListener('keydown', e => {
    const i = tabs.indexOf(e.target.closest('[role="tab"]'));
    if (i < 0 || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    let j;
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') j = (i+1)%tabs.length;
    else if (e.key === 'Home') j = 0;
    else if (e.key === 'End') j = tabs.length-1;
    else return;
    e.preventDefault();
    tabs[j].click(); tabs[j].focus();
  });
})();

/* Catalogues Sixième–Quatrième : les liens basculent déjà les panneaux.
   Exposer ce comportement comme deux onglets accessibles, sans remplacer le
   contrôleur historique (aria-current et fragment nécessaires au style). */
(() => {
  const script = document.currentScript;
  if (!script || !script.src) return;
  const root = new URL('./college/', script.src).pathname;
  if (!location.pathname.startsWith(root) ||
      !/^(sixieme|cinquieme|quatrieme)\/[^/]+\/(?:index(?:\.html)?)?$/.test(location.pathname.slice(root.length))) return;
  const bars = document.querySelectorAll('main nav.tabs[aria-label="Ressources de la matière"]');
  if (bars.length !== 1) return;
  const bar = bars[0];
  const tabs = Array.from(bar.children);
  const keys = ['fiches','exercices'];
  if (tabs.length !== keys.length || tabs.some((b,i) =>
      !b.matches('a[href]') || b.getAttribute('href') !== '#'+keys[i])) return;
  const panels = keys.map(k => document.getElementById(k));
  if (panels.some(p => !p || p.parentElement !== bar.parentElement || !p.matches('section.panel'))) return;
  const current = tabs.filter(b => b.getAttribute('aria-current') === 'true');
  if (current.length !== 1 || panels.some((p,i) => p.hidden === (tabs[i] === current[0]))) return;
  const ids = keys.map((k,i) => tabs[i].id || 'college-tab-'+k);
  if (new Set(ids).size !== ids.length || ids.some((id,i) => {
    const n = document.getElementById(id); return n && n !== tabs[i];
  })) return;
  bar.setAttribute('role','tablist');
  tabs.forEach((b,i) => {
    b.id = ids[i];
    b.setAttribute('role','tab');
    b.setAttribute('aria-controls',panels[i].id);
    panels[i].setAttribute('role','tabpanel');
    panels[i].setAttribute('aria-labelledby',b.id);
    panels[i].tabIndex = 0;
  });
  const sync = () => tabs.forEach(b => {
    const on = b.getAttribute('aria-current') === 'true';
    b.setAttribute('aria-selected',String(on));
    b.tabIndex = on ? 0 : -1;
  });
  sync();
  bar.addEventListener('click', e => {
    if (tabs.includes(e.target.closest('[role="tab"]'))) sync();
  });
  bar.addEventListener('keydown', e => {
    const i = tabs.indexOf(e.target.closest('[role="tab"]'));
    if (i < 0 || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    let j;
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') j = (i+1)%tabs.length;
    else if (e.key === 'Home') j = 0;
    else if (e.key === 'End') j = tabs.length-1;
    else if (e.key === ' ') j = i;
    else return;
    e.preventDefault();
    tabs[j].click(); tabs[j].focus();
  });
})();
