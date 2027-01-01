const assert=require('node:assert/strict'), vm=require('node:vm'), fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'..','site-nav.js'),'utf8');
const code=src.slice(src.indexOf('/* Catalogues Sixième–Quatrième'));
function fixture({initial=0,prefix='',route='/college/sixieme/mathematiques/',malformed=false,mismatch=false,collision=false}={}){
  const keys=['fiches','exercices'], handlers={}, parent={};
  let focused=null, selected=initial, hash='#'+keys[initial];
  class E {
    constructor(kind,key){this.kind=kind;this.attrs={};this.tabIndex=0;
      if(kind==='tab'){this.id='';this.setAttribute('href','#'+key);if(key===keys[initial])this.setAttribute('aria-current','true')}
      if(kind==='panel'){this.id=key;this.parentElement=parent;this.hidden=key!==keys[initial]}}
    matches(s){return s==='a[href]'?this.kind==='tab':s==='section.panel'?this.kind==='panel':false}
    closest(){return this.kind==='tab'?this:null}
    setAttribute(k,v){this.attrs[k]=String(v)} getAttribute(k){return this.attrs[k]??null}
    focus(){focused=this}
    click(){selected=tabs.indexOf(this);tabs.forEach((b,i)=>{if(i===selected)b.setAttribute('aria-current','true');else delete b.attrs['aria-current']});panels.forEach((p,i)=>p.hidden=i!==selected);hash='#'+keys[selected];handlers.click?.({target:this})}
    press(key,opts={}){const e={key,target:this,defaultPrevented:false,preventDefault(){this.defaultPrevented=true},...opts};handlers.keydown?.(e);return e.defaultPrevented}
  }
  const tabs=keys.map(k=>new E('tab',k)),panels=keys.map(k=>new E('panel',k)),bar=new E('bar');
  bar.children=tabs;bar.parentElement=parent;bar.addEventListener=(k,v)=>handlers[k]=v;
  if(malformed)tabs[1].setAttribute('href','#wrong');
  if(mismatch)panels[1].hidden=!panels[1].hidden;
  const document={currentScript:{src:'https://test.example'+prefix+'/site-nav.js?v=1'},
    getElementById:id=>collision&&id==='college-tab-fiches'?{}:[...tabs,...panels].find(o=>o.id===id)||null,
    querySelectorAll:s=>s==='main nav.tabs[aria-label="Ressources de la matière"]'?[bar]:[]};
  vm.runInNewContext(code,{document,location:{pathname:prefix+route},URL});
  return {tabs,panels,bar,handlers,focused:()=>focused,hash:()=>hash,selected:()=>selected};
}
function active(f,n){
  f.tabs.forEach((t,i)=>{
    const p=f.panels[i];assert.equal(t.tabIndex,i===n?0:-1);assert.equal(t.getAttribute('aria-selected'),String(i===n));assert.equal(t.getAttribute('aria-current'),i===n?'true':null);
    assert.equal(p.hidden,i!==n);assert.equal(p.tabIndex,0);assert.equal(t.getAttribute('role'),'tab');assert.equal(p.getAttribute('role'),'tabpanel');
    assert.equal(t.getAttribute('aria-controls'),p.id);assert.equal(p.getAttribute('aria-labelledby'),t.id);
  });
  assert.equal(f.bar.getAttribute('role'),'tablist');assert.equal(f.hash(),'#'+f.panels[n].id);assert.equal(f.selected(),n);
}
for(const classe of ['sixieme','cinquieme','quatrieme'])for(const prefix of ['', '/bac-s2-maths-senegal'])for(const initial of [0,1]){
  const f=fixture({initial,prefix,route:'/college/'+classe+'/mathematiques/index.html'});active(f,initial);
  assert.ok(f.tabs[initial].press('ArrowRight'));const next=(initial+1)%2;active(f,next);assert.equal(f.focused(),f.tabs[next]);
  assert.ok(f.tabs[next].press('ArrowLeft'));active(f,initial);
  f.tabs[initial].press('End');active(f,1);f.tabs[1].press('Home');active(f,0);
  assert.ok(f.tabs[1].press(' '));active(f,1);
  assert.equal(f.tabs[1].press('ArrowRight',{ctrlKey:true}),false);active(f,1);
  f.tabs[0].click();active(f,0);
}
for(const opts of [{route:'/college/bfem/maths/'},{route:'/lycee/premiere/s1/maths/'},{route:'/college/quatrieme/'},{malformed:true},{mismatch:true},{collision:true}]){
  const f=fixture(opts);assert.deepEqual(Object.keys(f.handlers),[]);assert.equal(f.tabs[1].getAttribute('role'),null);
}
console.log('Collège : 12 états initiaux, clic, flèches, Home/End/Espace et 6 exclusions - OK');
