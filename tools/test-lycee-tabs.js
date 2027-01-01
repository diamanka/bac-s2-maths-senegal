const assert=require('node:assert/strict'), vm=require('node:vm'), fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'..','site-nav.js'),'utf8');
const code=src.slice(src.indexOf('/* Accessibilité des catalogues de matières du lycée'));
function fixture({initial=0,prefix='',route='/lycee/premiere/s1/svt/',malformed=false,mismatch=false,collision=false}={}){
  const keys=['fiches','exercices'], handlers={}, parent={};
  let focused=null, selected=initial, hash='#'+keys[initial];
  class E {
    constructor(kind,key){this.kind=kind;this.attrs={};this.tabIndex=0;
      if(kind==='tab'){this.id='t-'+key;this.setAttribute('aria-controls',key);this.setAttribute('aria-selected',String(key===keys[initial]))}
      if(kind==='panel'){this.id=key;this.parentElement=parent;this.hidden=key!==keys[initial];this.setAttribute('aria-labelledby','t-'+key)}}
    matches(s){return s==='button[role="tab"]'?this.kind==='tab':s==='section.panel[role="tabpanel"]'?this.kind==='panel':false}
    closest(){return this.kind==='tab'?this:null}
    setAttribute(k,v){this.attrs[k]=String(v)} getAttribute(k){return this.attrs[k]??null}
    focus(){focused=this}
    click(){selected=tabs.indexOf(this);tabs.forEach((b,i)=>b.setAttribute('aria-selected',String(i===selected)));panels.forEach((p,i)=>p.hidden=i!==selected);hash='#'+keys[selected];handlers.click?.({target:this})}
    press(key,opts={}){const e={key,target:this,defaultPrevented:false,preventDefault(){this.defaultPrevented=true},...opts};handlers.keydown?.(e);return e.defaultPrevented}
  }
  const tabs=keys.map(k=>new E('tab',k)),panels=keys.map(k=>new E('panel',k)),bar=new E('bar');
  bar.children=tabs;bar.parentElement=parent;bar.addEventListener=(k,v)=>handlers[k]=v;
  if(malformed)panels[1].setAttribute('aria-labelledby','wrong');
  if(mismatch)panels[1].hidden=!panels[1].hidden;
  const document={currentScript:{src:'https://test.example'+prefix+'/site-nav.js?v=1'},
    getElementById:id=>collision&&id==='t-fiches'?{}:[...tabs,...panels].find(o=>o.id===id)||null,
    querySelectorAll:s=>s==='main .tabs[role="tablist"]'?[bar]:[]};
  vm.runInNewContext(code,{document,location:{pathname:prefix+route},URL});
  return {tabs,panels,handlers,focused:()=>focused,hash:()=>hash,selected:()=>selected};
}
function active(f,n){
  f.tabs.forEach((t,i)=>{
    const p=f.panels[i];assert.equal(t.tabIndex,i===n?0:-1);assert.equal(t.getAttribute('aria-selected'),String(i===n));assert.equal(p.hidden,i!==n);assert.equal(p.tabIndex,0);
    assert.equal(t.getAttribute('aria-controls'),p.id);assert.equal(p.getAttribute('aria-labelledby'),t.id);
  });
  assert.equal(f.hash(),'#'+f.panels[n].id);assert.equal(f.selected(),n);
}
for(const route of ['/lycee/premiere/s1/svt/','/lycee/seconde/s/maths/index.html'])for(const prefix of ['', '/bac-s2-maths-senegal'])for(const initial of [0,1]){
  const f=fixture({initial,prefix,route});active(f,initial);
  assert.ok(f.tabs[initial].press('ArrowRight'));const next=(initial+1)%2;active(f,next);assert.equal(f.focused(),f.tabs[next]);
  assert.ok(f.tabs[next].press('ArrowLeft'));active(f,initial);
  f.tabs[initial].press('End');active(f,1);f.tabs[1].press('Home');active(f,0);
  assert.equal(f.tabs[0].press('ArrowRight',{ctrlKey:true}),false);active(f,0);
  assert.equal(f.tabs[0].press('ArrowDown'),false);active(f,0);
  f.tabs[1].click();active(f,1);
}
for(const opts of [{route:'/college/bfem/maths/'},{route:'/lycee/premiere/'},{malformed:true},{mismatch:true},{collision:true}]){
  const f=fixture(opts);assert.deepEqual(Object.keys(f.handlers),[]);assert.equal(f.tabs[1].tabIndex,0);
}
console.log('Lycée : 8 états initiaux, clic, flèches, Home/End et 5 exclusions - OK');
