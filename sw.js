var CACHE="bac-s2-v1241";
var CORE=["./","index.html","bac.html","site-nav.css","site-nav.js","manifest.json","icon-192.png","icon-512.png"];
self.addEventListener("install",function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(CORE)}).then(function(){return self.skipWaiting()}))});
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k.indexOf("bac-s2-")===0&&k!==CACHE}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}))});
// Cloudflare sert « page.html » sous « page » : hors connexion, essayer les deux adresses.
function horsLigne(req){
 var u=new URL(req.url), urls=[req];
 if(/\/index\.html$/.test(u.pathname))urls.push(u.origin+u.pathname.slice(0,-10)+u.search);
 else if(/\.html$/.test(u.pathname))urls.push(u.origin+u.pathname.slice(0,-5)+u.search);
 else if(!/\/$/.test(u.pathname))urls.push(u.origin+u.pathname+".html"+u.search);
 urls.push("./");
 return urls.reduce(function(p,x){return p.then(function(hit){return hit||caches.match(x)})},Promise.resolve()).then(function(hit){
  if(!hit)return Response.error();
  // Une réponse issue d'une redirection est refusée pour une navigation : la reconstruire.
  if(!hit.redirected)return hit;
  return hit.blob().then(function(b){return new Response(b,{status:hit.status,statusText:hit.statusText,headers:hit.headers})});
 });
}
self.addEventListener("fetch",function(e){
 if(new URL(e.request.url).searchParams.has("qa-responsive"))return;
 // Administration et GitHub : jamais de copie gardée sur l’appareil.
 if(e.request.cache==="no-store"||/\/administration\//.test(new URL(e.request.url).pathname)||new URL(e.request.url).hostname==="api.github.com")return;
 if(e.request.method!=="GET"||e.request.headers.has("range"))return;
 if(e.request.mode==="navigate"){
  e.respondWith(fetch(e.request).then(function(res){
   if(!res||!res.ok)return res;
   var cp=res.clone();
   return cp.blob().then(function(b){
    if(b.size>0)return caches.open(CACHE).then(function(c){return c.put(e.request,res.clone())}).catch(function(){}).then(function(){return res});
    return horsLigne(e.request)
   });
  }).catch(function(){return horsLigne(e.request)}));
  return;
 }
 // Les scripts des corrigés et du catalogue doivent être actualisés même si une ancienne version est en cache.
 var u=new URL(e.request.url), doc=new URL("corrections/document.js",self.registration.scope), catalogue=new URL("annales-ui.js",self.registration.scope);
 if(u.origin===doc.origin&&(u.pathname===doc.pathname||u.pathname===catalogue.pathname)){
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


