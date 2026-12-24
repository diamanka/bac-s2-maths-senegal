(function(){
var nav=document.querySelector(".lvl");if(!nav)return;
var touch=window.matchMedia&&matchMedia("(hover:none)").matches;
function closeAll(){nav.querySelectorAll("li.open").forEach(function(l){l.classList.remove("open")})}
nav.querySelectorAll("li.has>a.l").forEach(function(a){
 a.addEventListener("click",function(e){
  if(!touch)return;
  var li=a.parentNode;
  if(!li.classList.contains("open")){e.preventDefault();closeAll();li.classList.add("open")}
 })
});
document.addEventListener("click",function(e){if(!nav.contains(e.target))closeAll()});
})();
