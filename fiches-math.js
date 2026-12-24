/* Formules des fiches (24/12/2026) : KaTeX 0.16.11 comme le reste du site (voir corrections/document.js).
   Fractions à barre horizontale, radical couvrant l'expression, indices à la place des underscores.
   Chargé seulement si la page contient des formules \( ... \) ou \[ ... \]. */
(function(){
  var main=document.body;
  var st=document.createElement('style');st.textContent='.katex.large{display:inline-block;max-width:100%;overflow-x:auto;overflow-y:hidden;vertical-align:middle}';document.head.appendChild(st);
  if(!/\\\(|\\\[/.test(main.textContent||''))return;
  var base='https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/';
  function css(h){return new Promise(function(r){var l=document.createElement('link');l.rel='stylesheet';l.href=h;l.onload=function(){r(1)};l.onerror=function(){r(0)};document.head.appendChild(l)})}
  function js(s){return new Promise(function(r){var e=document.createElement('script');e.src=s;e.onload=function(){r(1)};e.onerror=function(){r(0)};document.head.appendChild(e)})}
  css(base+'katex.min.css').then(function(){return js(base+'katex.min.js')}).then(function(){return js(base+'contrib/auto-render.min.js')}).then(function(){
    if(!window.renderMathInElement)return;
    renderMathInElement(main,{delimiters:[{left:'\\[',right:'\\]',display:true},{left:'\\(',right:'\\)',display:false}],throwOnError:false,strict:false});
    function mesure(){var W=document.documentElement.clientWidth;document.querySelectorAll('.katex').forEach(function(k){if(k.classList.contains('large'))return;if(k.getBoundingClientRect().right>W-24||k.scrollWidth>W-40)k.classList.add('large')})}
    mesure();setTimeout(mesure,500);setTimeout(mesure,1500);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(mesure);
    document.documentElement.classList.add('fiche-math');
  });
})();
