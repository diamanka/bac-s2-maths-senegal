/* Barre des niveaux commune : Accueil · Collège · Lycée · Concours · Liens utiles · Contact.
   Harmonisation avec la page d'accueil (Grok, 25/12/2026).
   - Complète une barre .lvl existante (ajoute Liens utiles et Contact, complète le sous-menu Concours et rattache le CFEE au Collège).
   - Insère la barre en haut des pages qui n'en ont pas (pages chargées avec site-nav.js au déploiement).
   - Ajoute le pied de page commun (texte et liens) sur toutes les pages.
   - Ne s'exécute pas dans un cadre intégré (lecteur de corrigés) ni sur une redirection. */
(function(){
var self=document.currentScript;
var src=self?self.getAttribute("src")||"":"";
var prefix=src.replace(/site-nav\.js.*$/,"");
if(!self){var all=document.querySelectorAll('script[src*="site-nav.js"]');if(all.length)prefix=(all[all.length-1].getAttribute("src")||"").replace(/site-nav\.js.*$/,"")}
var framed=false;try{framed=window.self!==window.top}catch(e){framed=true}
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
 var hasLiens=false,hasContact=false,concoursLi=null,collegeLi=null;
 for(var i=0;i<tops.length;i++){
  var t=(tops[i].textContent||"").trim();
  if(t==="Liens utiles"||t==="Universités")hasLiens=true;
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
 if(!hasLiens)ul.appendChild(el('<li><a class="l" href="'+prefix+'universites/">Liens utiles</a></li>'));
 if(!hasContact)ul.appendChild(el('<li><a class="l" href="'+prefix+'contact/">Contact</a></li>'));
}
var PIED="Annales du Sénégal · CFEE, BFEM, bac et concours : sujets, corrigés, fiches et exercices.";
function footer(){
 /* Pied commun sur toutes les pages (demande d'Ousmane, 26/12/2026) : ajouté sous les mentions propres à la page, jamais à leur place. */
 var tous=document.querySelectorAll("footer"),f=tous[tous.length-1],texte=f?(f.textContent||"").replace(/\s+/g," "):"";
 if(f&&f.querySelector(".foot-links"))return;
 var commun=f&&texte.indexOf("Annales du Sénégal ·")!==-1;
 if(!f||!commun&&f.closest("main,article,section,dialog,details")){f=document.createElement("footer");f.className="lvl-pied";document.body.appendChild(f)}
 var host=f.querySelector(":scope>.wrap")||f;
 if(!commun){var t=document.createElement("div");t.className="lvl-pied-texte";t.textContent=PIED;host.appendChild(t)}
 var d=document.createElement("div");d.className="foot-links";
 [["college/","Collège"],["lycee/","Lycée"],["concours/","Concours"],["universites/","Liens utiles"],["actualites/","Actualités"],["recherche/","Recherche"]].forEach(function(x){
  var a=document.createElement("a");a.href=prefix+x[0];a.textContent=x[1];d.appendChild(a)});
 host.appendChild(d);
 f.classList.add("lvl-foot");
}
function bind(nav){
 /* Tactile : le premier tap sur Collège, Lycée ou Concours ouvre le sous-menu (li.open) sans naviguer ;
    le second tap sur le même onglet, ou un tap sur un lien du sous-menu, navigue normalement.
    Détection à chaque tap : pointerType "touch"/"pen", ou écran sans survol / pointeur grossier.
    On ne dépend plus seulement de (hover:none) lu une fois au chargement, ni de :hover (peu fiable sur iOS). */
 function coarse(){return !!(window.matchMedia&&matchMedia("(hover:none), (pointer:coarse)").matches)}
 function isTouchTap(e){
  var pt=e&&e.pointerType;
  if(pt==="touch"||pt==="pen")return true;
  return coarse();
 }
 function setOpen(li,on){
  li.classList.toggle("open",on);
  var a=li.querySelector(":scope>.college-toggle")||li.querySelector(":scope>a.l");
  if(a)a.setAttribute("aria-expanded",on?"true":"false");
 }
 function closeAll(except){nav.querySelectorAll("li.has").forEach(function(l){if(l!==except)setOpen(l,false)})}
 nav.querySelectorAll("li.has>a.l").forEach(function(a){
  if((a.textContent||"").trim()==="Collège"){
   var li=a.parentNode,sub=li.querySelector(".sub");
   if(sub){li.classList.add("college-split");sub.id="lvl-college-classes";var btn=document.createElement("button");btn.type="button";btn.className="college-toggle";btn.textContent="▾";btn.setAttribute("aria-label","Afficher les classes du collège");btn.setAttribute("aria-controls",sub.id);btn.setAttribute("aria-expanded","false");a.after(btn);btn.addEventListener("click",function(){var on=!li.classList.contains("open");closeAll(li);setOpen(li,on)});return;}
  }
  a.setAttribute("aria-haspopup","true");
  a.setAttribute("aria-expanded","false");
  a.addEventListener("click",function(e){
   if(!isTouchTap(e))return;
   var li=a.parentNode;
   if(!li.classList.contains("open")){e.preventDefault();closeAll(li);setOpen(li,true)}
  })
 });
 document.addEventListener("click",function(e){if(!nav.contains(e.target))closeAll()});
 // iOS Safari n'émet pas toujours de « click » sur un élément non interactif : fermer aussi au pointerdown extérieur.
 document.addEventListener("pointerdown",function(e){if(!nav.contains(e.target))closeAll()},true);
 document.addEventListener("keydown",function(e){if(e.key==="Escape")closeAll()});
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
function run(){
 if(framed||redir)return;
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
 if(window.ResizeObserver)new ResizeObserver(setH).observe(nav);else window.addEventListener("resize",setH);
 backToTop();
}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",run);else run();
})();
