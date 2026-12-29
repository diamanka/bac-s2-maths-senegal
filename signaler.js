/* Bouton « Signaler une erreur » sous chaque sujet ouvert (demande d'Ousmane, 29/12/2026).
   Rien n'est envoyé au site : le message est préparé, puis l'élève l'envoie lui-même par WhatsApp ou par e-mail. */
(function(){
  if(window.top!==window.self||!window.HTMLDialogElement)return;
  var MAIL='annalessenegal@gmail.com',WA='33602197367',boite,sujet='';
  var TYPES=['Le document ne s’affiche pas','Mauvaise année, matière ou mauvais groupe','Page manquante ou illisible','Erreur dans le corrigé','Erreur dans l’énoncé','Autre'];
  var st=document.createElement('style');
  st.textContent='.sig-b{display:block;margin:14px auto 6px;min-height:44px;padding:8px 16px;border:1px solid currentColor;border-radius:10px;background:transparent;color:inherit;font:600 .95rem system-ui,sans-serif;cursor:pointer}'+
  '.sig-d{box-sizing:border-box;margin:auto;width:calc(100% - 24px);max-width:440px;border:0;border-radius:14px;padding:18px;background:#fff;color:#16213a;font:1rem/1.45 system-ui,sans-serif;text-align:left}.sig-d::backdrop{background:#0009}.sig-d *{box-sizing:border-box}'+
  '.sig-d h2{font:700 1.2rem system-ui,sans-serif;margin:0 0 6px;color:inherit}.sig-d p{margin:0 0 12px;color:inherit}.sig-d label{display:block;font-weight:600;margin:0 0 12px}.sig-d select,.sig-d textarea{display:block;width:100%;margin-top:5px;padding:10px;font:inherit;font-weight:400;border:1px solid #9aa7bf;border-radius:9px;background:#fff;color:#16213a}'+
  '.sig-d a,.sig-d button{display:block;width:100%;min-height:46px;margin:8px 0 0;padding:11px;border:0;border-radius:10px;text-align:center;text-decoration:none;font:650 1rem system-ui,sans-serif;cursor:pointer}.sig-wa{background:#0b7a3b!important;color:#fff!important}.sig-ma{background:#1b5fc4!important;color:#fff!important}.sig-x{background:#e8edf6!important;color:#16213a!important}.sig-d small{display:block;margin-top:10px;color:#55607a}'+
  ':root[data-theme="dark"] .sig-d{background:#18223a;color:#eef2fb}:root[data-theme="dark"] .sig-d :is(select,textarea){background:#0f1626;color:#eef2fb}:root[data-theme="dark"] .sig-d small{color:#aeb9d2}@media print{.sig-b{display:none}}';
  document.head.appendChild(st);
  function propre(t){return String(t||'').replace(/\s+/g,' ').trim()}
  function message(){
    var d=propre(boite.querySelector('textarea').value);
    return 'Signalement – Annales du Sénégal\nSujet : '+sujet+'\nProblème : '+boite.querySelector('select').value+(d?'\nDétail : '+d:'')+'\nPage : '+location.origin+location.pathname;
  }
  function liens(){
    var m=encodeURIComponent(message());
    boite.querySelector('.sig-wa').href='https://wa.me/'+WA+'?text='+m;
    boite.querySelector('.sig-ma').href='mailto:'+MAIL+'?subject='+encodeURIComponent('Signalement : '+sujet)+'&body='+m;
  }
  function creer(){
    boite=document.createElement('dialog');boite.className='sig-d';boite.setAttribute('aria-labelledby','sig-t');
    boite.innerHTML='<h2 id="sig-t">Signaler une erreur</h2><p class="sig-s"></p><label>Quel est le problème ?<select></select></label><label>Précisez (facultatif)<textarea rows="3" maxlength="600" placeholder="Exemple : question 2 de l’exercice 1"></textarea></label><a class="sig-wa" target="_blank" rel="noopener noreferrer">Envoyer par WhatsApp</a><a class="sig-ma">Envoyer par e-mail</a><button type="button" class="sig-x">Fermer</button><small>Votre message s’ouvre déjà écrit ; il part seulement quand vous l’envoyez. N’y mettez pas d’informations personnelles.</small>';
    TYPES.forEach(function(t){var o=document.createElement('option');o.textContent=t;boite.querySelector('select').appendChild(o)});
    boite.addEventListener('input',liens);boite.addEventListener('change',liens);
    boite.querySelector('.sig-x').onclick=function(){boite.close()};
    boite.onclick=function(e){if(e.target===boite)boite.close()};
    document.body.appendChild(boite);
  }
  function ouvrir(nom){
    if(!boite)creer();
    var h=document.querySelector('h1');sujet=propre((h?h.textContent:document.title)+', '+nom);
    boite.querySelector('.sig-s').textContent=sujet;boite.querySelector('textarea').value='';boite.querySelector('select').selectedIndex=0;liens();boite.showModal();
  }
  function bouton(nom){
    var b=document.createElement('button');b.type='button';b.className='sig-b';b.textContent='Signaler une erreur';
    b.onclick=function(){ouvrir(nom())};return b;
  }
  function nomCarte(c){
    var s=c.querySelector(':scope > summary');
    return [].slice.call(s.children).filter(function(x){return !x.classList.contains('ann-ok')}).map(function(x){return propre(x.textContent)}).filter(Boolean).join(', ')||propre(s.textContent);
  }
  document.addEventListener('toggle',function(e){
    var c=e.target;if(!c.matches||!c.matches('details.ann-card')||!c.open)return;
    var d=c.querySelector(':scope > .ann-docs');if(!d||d.querySelector('.sig-b'))return;
    d.insertBefore(bouton(function(){return nomCarte(c)}),d.querySelector(':scope > .ann-close'));
  },true);
  /* Pages du bac : le sujet ouvert remplace la liste (bouton « Toutes les années »). */
  function vue(){
    var r=document.getElementById('bk'),u=r&&r.closest('.ann-ui');if(!u||u.querySelector('.sig-b'))return;
    u.appendChild(bouton(function(){return propre((u.querySelector('h2')||{}).textContent)}));
  }
  window.signalerErreur=ouvrir;
  var app=document.getElementById('app');
  if(app){vue();new MutationObserver(vue).observe(app,{childList:true})}
})();
