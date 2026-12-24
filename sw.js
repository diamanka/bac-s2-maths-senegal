<<<<<<< HEAD
var CACHE="bac-s2-v671";
=======
<<<<<<< HEAD
var CACHE="bac-s2-v667";
=======
var CACHE="bac-s2-v666";
>>>>>>> 530f145 (Unités en oblique (m/s, J/kg, mol/L) dans toutes les fiches ; fractions réelles inchangées)
>>>>>>> 95522a9 (Schémas dans les fiches de Première physique-chimie (lentille, condensateur, pile, champ, interférences, isomères, benzène))
var CORE=["./","index.html","bac.html","site-nav.css","site-nav.js","manifest.json","icon-192.png","icon-512.png"];
self.addEventListener("install",function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(CORE)}).then(function(){return self.skipWaiting()}))});
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k.indexOf("bac-s2-")===0&&k!==CACHE}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}))});
self.addEventListener("fetch",function(e){
 if(e.request.method!=="GET"||e.request.headers.has("range"))return;
 if(e.request.mode==="navigate"){
  e.respondWith(fetch(e.request).then(function(res){
   if(!res||!res.ok)return res;
   var cp=res.clone();
   return cp.blob().then(function(b){
    if(b.size>0){caches.open(CACHE).then(function(c){c.put(e.request,res.clone())});return res}
    return caches.match(e.request).then(function(hit){return hit||caches.match("./")})
   });
  }).catch(function(){return caches.match(e.request).then(function(hit){return hit||caches.match("./")})}));
  return;
 }
 // Le script des corrigés doit être actualisé même si l’ancienne version est en cache.
 var u=new URL(e.request.url), doc=new URL("corrections/document.js",self.registration.scope);
 if(u.origin===doc.origin&&u.pathname===doc.pathname){
  e.respondWith(fetch(e.request,{cache:"reload"}).then(function(res){
   if(!res.ok)throw new Error("Script indisponible");
   var cp=res.clone();
   return caches.open(CACHE).then(function(c){return c.put(e.request,cp)}).catch(function(){}).then(function(){return res});
  }).catch(function(){return caches.match(e.request).then(function(hit){return hit||Response.error()})}));
  return;
 }
 e.respondWith(caches.match(e.request).then(function(hit){
  var net=fetch(e.request).then(function(res){if(res&&res.ok&&res.status===200&&new URL(e.request.url).origin===location.origin&&res.headers.get("content-length")!=="0"){var cp=res.clone();caches.open(CACHE).then(function(c){c.put(e.request,cp)})}return res}).catch(function(){return hit});
  return hit||net;
 }));
});
