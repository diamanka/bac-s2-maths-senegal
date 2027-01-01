/* Regression du comportement des onglets. Exécution : node tools/test-statistiques-ui.js.
   Le petit DOM ci-dessous représente les deux modèles de barres, sans dépendance npm. */
const assert=require('node:assert/strict'), vm=require('node:vm'), fs=require('node:fs'), path=require('node:path');
const source=fs.readFileSync(path.join(__dirname,'..','statistiques-ui.js'),'utf8');
function fixture(roles=true, initial='annales', hash=''){
  let doc;
  class E {
    constructor(tag, cls='', attrs={}) {
      this.tag=tag;this.className=cls;this.attrs={...attrs};this.dataset={};this.children=[];this.parentNode=null;this.listeners={};this.hidden=false;this.tabIndex=0;
      this.classList={contains:k=>this.className.split(/\s+/).includes(k),toggle:(k,on)=>{let a=this.className.split(/\s+/).filter(Boolean).filter(x=>x!==k);if(on)a.push(k);this.className=a.join(' ')},add:k=>this.classList.toggle(k,true),remove:k=>this.classList.toggle(k,false)};
    }
    get id(){return this.attrs.id||''}set id(x){this.attrs.id=x}
    get isConnected(){return this===doc.documentElement||!!this.parentNode?.isConnected}
    setAttribute(k,v){this.attrs[k]=String(v)} getAttribute(k){return this.attrs[k]??null} hasAttribute(k){return k in this.attrs}removeAttribute(k){delete this.attrs[k]}
    matches(s){if(s==='button')return this.tag==='button';if(s==='.panel[data-p]')return this.classList.contains('panel')&&'p'in this.dataset;
      if(s==='[role="tab"]')return this.attrs.role==='tab';if(s==='[data-stf]')return 'stf'in this.dataset;if(s==='[data-st]')return 'st'in this.dataset;
      if(s==='#bt-ann'||s==='#pt-ann')return this.id===s.slice(1);
      if(s==='.tabs>[data-t^="ann"]')return this.parentNode?.classList.contains('tabs')&&this.dataset.t?.startsWith('ann');
      if(s.startsWith('.'))return this.classList.contains(s.slice(1));return this.tag===s;}
    findAll(){return this.children.flatMap(x=>[x,...x.findAll()])}
    querySelectorAll(s){return this.findAll().filter(x=>s.split(',').some(t=>x.matches(t)))}
    querySelector(s){return this.querySelectorAll(s)[0]||null}
    closest(s){return this.matches(s)?this:this.parentNode?.closest(s)||null}
    contains(e){return this===e||this.findAll().includes(e)}
    appendChild(e){e.remove();e.parentNode=this;this.children.push(e);return e}
    after(e){const p=this.parentNode;e.remove();e.parentNode=p;p.children.splice(p.children.indexOf(this)+1,0,e)}
    remove(){if(this.parentNode){this.parentNode.children=this.parentNode.children.filter(x=>x!==this);this.parentNode=null}}
    addEventListener(type,fn,capture=false){(this.listeners[type]??=[]).push({fn,capture})}
    dispatch(type,opts={}){const e={target:this,defaultPrevented:false,stopped:false,preventDefault(){this.defaultPrevented=true},stopImmediatePropagation(){this.stopped=true},...opts};const chain=[];for(let p=this;p;p=p.parentNode)chain.push(p);
      for(const p of chain.slice().reverse()){for(const l of p.listeners[type]||[])if(l.capture&&!e.stopped)l.fn(e)}
      for(const p of chain){for(const l of p.listeners[type]||[])if(!l.capture&&!e.stopped)l.fn(e)}return e;}
    click(){this.dispatch('click')}focus(){doc.activeElement=this}
  }
  const root=new E('html'),body=new E('body'),main=new E('main'),bar=new E('div','tabs',roles?{role:'tablist'}:{});
  root.appendChild(body);body.appendChild(main);main.appendChild(bar);
  const names=['annales','fiches','exercices'];
  const tabs=names.map(t=>{let b=new E('button','tab'+(t===initial?' on':''),roles?{role:'tab','aria-selected':String(t===initial)}:{});b.dataset.t=t;bar.appendChild(b);return b});
  const panels=names.map(t=>{let x=new E('section','panel');x.dataset.p=t;x.hidden=t!==initial;main.appendChild(x);return x});
  tabs.forEach(b=>b.addEventListener('click',()=>{tabs.forEach(x=>{x.classList.toggle('on',x===b);if(roles)x.setAttribute('aria-selected',x===b)});panels.forEach(x=>x.hidden=x.dataset.p!==b.dataset.t)}));
  const template=new E('template','',{id:'st-source'});
  template.content={cloneNode(){let x=new E('div','st');for(const k of ['1','all']){let b=new E('button','',{'aria-pressed':String(k==='1')});b.dataset.stf=k;x.appendChild(b);let p=new E('div');p.dataset.st=k;p.hidden=k!=='1';x.appendChild(p)}return x}};
  body.appendChild(template);
  doc={documentElement:root,body,activeElement:null,querySelector:s=>root.querySelector(s),getElementById:id=>root.findAll().find(x=>x.id===id)||null,createElement:t=>new E(t)};
  let observe,events={},location={hash};vm.runInNewContext(source,{document:doc,location,MutationObserver:class{constructor(cb){observe=cb}observe(){}},addEventListener:(k,fn)=>events[k]=fn});
  const stat=bar.querySelector('.st-onglet'),panel=()=>main.querySelector('.st-panneau');
  return {doc,root,main,bar,tabs,panels,stat,panel,location,events,observe};
}
function active(f,n){
  const all=[...f.tabs,f.stat], p=[...f.panels,f.panel()];
  for(let i=0;i<4;i++){const b=all[i], x=p[i];
    assert.equal(b.getAttribute('role'),'tab');assert.equal(b.getAttribute('aria-selected'),String(i===n));assert.equal(b.getAttribute('aria-pressed'),null);
    assert.equal(b.tabIndex,i===n?0:-1);assert.equal(x.hidden,i!==n);assert.equal(x.getAttribute('role'),'tabpanel');assert.equal(b.getAttribute('aria-controls'),x.id);assert.equal(x.getAttribute('aria-labelledby'),b.id);assert.equal(x.tabIndex,0);assert.equal(b.classList.contains('on'),i===n);
  }
  assert.equal(f.root.classList.contains('st-mode'),n===3);
}
let f=fixture();active(f,0);assert.equal(f.bar.getAttribute('aria-label'),'Ressources de la matière');
f.stat.click();active(f,3);f.stat.dispatch('keydown',{key:'ArrowRight'});active(f,0);assert.equal(f.doc.activeElement,f.tabs[0]);
f.tabs[0].dispatch('keydown',{key:'ArrowLeft'});active(f,3);assert.equal(f.doc.activeElement,f.stat);
f.stat.dispatch('keydown',{key:'Home'});active(f,0);f.tabs[0].dispatch('keydown',{key:'End'});active(f,3);
f.tabs[2].click();active(f,2);f.tabs[2].dispatch('keydown',{key:'ArrowDown'});active(f,2);
assert.equal(f.tabs[2].dispatch('keydown',{key:'ArrowLeft',ctrlKey:true}).defaultPrevented,false);active(f,2);
f.stat.click();const panel=f.panel();panel.querySelectorAll('[data-stf]')[1].click();assert.equal(panel.querySelectorAll('[data-st]')[1].hidden,false);assert.equal(panel.querySelectorAll('[data-st]')[0].hidden,true);
f.tabs[1].click();active(f,1);f.stat.click();active(f,3);assert.equal(f.panel(),panel);assert.equal(panel.querySelectorAll('[data-st]')[1].hidden,false);f.observe();active(f,3);
for(const [start,n] of [['annales',0],['fiches',1],['exercices',2]])active(fixture(true,start),n);
f=fixture(true,'fiches','#statistiques');active(f,3);f.tabs[1].click();active(f,1);
f=fixture(false);assert.equal(f.stat.getAttribute('role'),null);assert.equal(f.panel(),null);f.stat.click();assert.equal(f.stat.getAttribute('aria-pressed'),'true');assert.equal(f.root.classList.contains('st-mode'),true);f.tabs[2].click();assert.equal(f.panel(),null);assert.equal(f.root.classList.contains('st-mode'),false);assert.equal(f.tabs[2].classList.contains('on'),true);
console.log('Tests onglets : activation, flèches et bouclage, Home/End, filtres, hash, trois onglets initiaux, modèle historique inchangé — OK');
