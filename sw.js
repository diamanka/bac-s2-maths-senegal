var CACHE="bac-s2-v81";
var FILES=["./", "index.html", "manifest.json", "icon-192.png", "icon-512.png", "sujets.html", "s1.html", "s2.html", "s2-maths.html", "s1-maths.html", "s2-physique.html", "s2-svt.html", "s1-svt.html", "s2-physique-corriges.html", "s1-physique-corriges.html", "s2-svt-corriges.html", "s1-physique.html", "sujet.html", "fiches/physique-s1/index.html", "fiches/physique-s1/esterification.html", "fiches/physique-s1/cinetique.html", "fiches/physique-s1/acides-bases.html", "fiches/physique-s1/nucleaire.html", "fiches/physique-s1/satellites.html", "fiches/physique-s1/projectiles-champs.html", "fiches/physique-s1/oscillations.html", "fiches/physique-s1/atome-photon.html", "fiches/physique-s1/cinematique-dynamique.html", "fiches/physique-s1/magnetisme-laplace.html", "fiches/physique-s1/dipoles-rl-rc.html", "fiches/physique-s1/interferences.html", "fiches/physique-s1/alcools-amines.html", "fiches/physique-s1/acides-carboxyliques.html"];
self.addEventListener("install",function(e){e.waitUntil(caches.open(CACHE).then(function(c){return c.addAll(FILES)}).then(function(){return self.skipWaiting()}))});
self.addEventListener("activate",function(e){e.waitUntil(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k!==CACHE}).map(function(k){return caches.delete(k)}))}).then(function(){return self.clients.claim()}))});
self.addEventListener("fetch",function(e){
 if(e.request.method!=="GET")return;
 e.respondWith(caches.match(e.request).then(function(hit){
  var net=fetch(e.request).then(function(res){if(res&&res.ok&&new URL(e.request.url).origin===location.origin){var cp=res.clone();caches.open(CACHE).then(function(c){c.put(e.request,cp)})}return res}).catch(function(){return hit});
  return hit||net;
 }));
});
