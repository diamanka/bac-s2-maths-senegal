var CACHE="bac-s2-v437";
var CORE=["./","index.html","manifest.json","icon-192.png","icon-512.png"];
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
 e.respondWith(caches.match(e.request).then(function(hit){
  var net=fetch(e.request).then(function(res){if(res&&res.ok&&res.status===200&&new URL(e.request.url).origin===location.origin&&res.headers.get("content-length")!=="0"){var cp=res.clone();caches.open(CACHE).then(function(c){c.put(e.request,cp)})}return res}).catch(function(){return hit});
  return hit||net;
 }));
});
