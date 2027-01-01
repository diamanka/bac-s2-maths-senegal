/* Contrat des onglets natifs BFEM/CFEE, sans dépendance de navigateur.
   Les événements reproduisent le clic natif puis la remontée vers tablist. */
const assert=require('node:assert/strict'), vm=require('node:vm'), fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'..','annales-ui.js'),'utf8');
const code=src.slice(src.indexOf('/* Onglets BFEM/CFEE sans statistiques'));
function fixture({initial=0, stats=false, prefix='', route='/college/bfem/technologie/', malformed=false, collision=false}={}){
  const names=['annales','fiches','exercices'], handlers={};
  let focused=null, selected=initial, hash='#'+names[initial];
  class E {
    constructor(kind,key){this.kind=kind;this.attrs={};this.id='';this.dataset={};this.tabIndex=0;
      if(kind==='tab'){this.dataset.t=key;this.setAttribute('role','tab');this.setAttribute('aria-selected',String(key===names[initial]))}
      if(kind==='panel'){this.dataset.p=key;this.hidden=key!==names[initial]}}
    matches(s){return s==='button.tab[role="tab"]'?this.kind==='tab':s==='section.panel[data-p]'?this.kind==='panel':false}
    closest(s){return s==='[role="tab"]'&&this.kind==='tab'?this:null}
    setAttribute(k,v){this.attrs[k]=String(v)} getAttribute(k){return this.attrs[k]??null} hasAttribute(k){return k in this.attrs}
    focus(){focused=this}
    click(){selected=tabs.indexOf(this);tabs.forEach((b,i)=>b.setAttribute('aria-selected',String(i===selected)));panels.forEach((p,i)=>p.hidden=i!==selected);hash='#'+this.dataset.t;handlers.click?.({target:this})}
    press(key,opts={}){const e={key,target:this,defaultPrevented:false,preventDefault(){this.defaultPrevented=true},...opts};handlers.keydown?.(e);return e.defaultPrevented}
  }
  const tabs=names.map(k=>new E('tab',k)),panels=names.map(k=>new E('panel',k)),bar=new E('bar');
  bar.children=tabs;bar.parentElement={children:[bar,...panels]};
  bar.addEventListener=(k,v)=>handlers[k]=v;
  if(malformed)panels[2].dataset.p='unexpected';
  const document={currentScript:{src:'https://test.example'+prefix+'/annales-ui.js?v=1'},
    getElementById:id=>stats&&id==='st-source'?{}:collision&&id==='bfem-tab-annales'?{}:[...tabs,...panels].find(o=>o.id===id)||null,
    querySelectorAll:s=>s==='main .tabs[role="tablist"]'?[bar]:[]};
  vm.runInNewContext(code,{document,location:{pathname:prefix+route},URL});
  return {tabs,panels,bar,handlers,focused:()=>focused,hash:()=>hash,selected:()=>selected};
}
function active(f,n){
  f.tabs.forEach((t,i)=>{
    const p=f.panels[i];assert.equal(t.tabIndex,i===n?0:-1);assert.equal(t.getAttribute('aria-selected'),String(i===n));
    assert.equal(p.hidden,i!==n);assert.equal(p.getAttribute('role'),'tabpanel');assert.equal(p.tabIndex,0);
    assert.equal(t.getAttribute('aria-controls'),p.id);assert.equal(p.getAttribute('aria-labelledby'),t.id);
    assert.ok(t.id&&p.id);
  });
  assert.equal(f.hash(),'#'+f.tabs[n].dataset.t);assert.equal(f.selected(),n);
}
for(const route of ['/college/bfem/technologie/','/college/cfee/arabe/'])for(const prefix of ['', '/bac-s2-maths-senegal'])for(const initial of [0,1,2]){
  const f=fixture({initial,prefix,route});active(f,initial);assert.equal(f.bar.getAttribute('aria-label'),'Ressources de la matière');
  assert.ok(f.tabs[initial].press('ArrowRight'));const next=(initial+1)%3;active(f,next);assert.equal(f.focused(),f.tabs[next]);
  assert.ok(f.tabs[next].press('ArrowLeft'));active(f,initial);
  f.tabs[initial].press('End');active(f,2);f.tabs[2].press('Home');active(f,0);
  assert.equal(f.tabs[0].press('ArrowRight',{ctrlKey:true}),false);active(f,0);
  assert.equal(f.tabs[0].press('ArrowDown'),false);active(f,0);
  f.tabs[1].click();active(f,1);
}
for(const opts of [{stats:true},{route:'/lycee/premiere/'},{malformed:true},{collision:true}]){
  const f=fixture(opts);assert.deepEqual(Object.keys(f.handlers),[]);assert.equal(f.tabs[0].getAttribute('aria-controls'),null);
}
console.log('BFEM/CFEE : 12 états initiaux, clic, flèches, Home/End et 4 exclusions - OK');
