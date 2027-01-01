const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'..','site-nav.js'),'utf8');
const code=src.slice(src.indexOf('function bind(nav){'),src.indexOf('function backToTop(){'));
function fixture(touch=false){
 const handlers={},groups=[];let active=null,hover=null;
 class E{
  constructor(tag,text=''){this.tag=tag;this.textContent=text;this.attrs={};this.handlers={};this.parentNode=null;this.children=[];this.id='';
   let set=new Set();this.classList={contains:k=>set.has(k),add:k=>set.add(k),remove:k=>set.delete(k),toggle:(k,on)=>on?set.add(k):set.delete(k)};
  }
  getAttribute(k){return this.attrs[k]??null}setAttribute(k,v){this.attrs[k]=String(v)}removeAttribute(k){delete this.attrs[k]}
  contains(e){while(e){if(e===this)return true;e=e.parentNode}return false}
  querySelector(q){return q===':scope>.sub'?this.children.find(e=>e.tag==='sub')||null:q===':scope>a.l'?this.children.find(e=>e.tag==='top')||null:q===':scope>.college-toggle'?this.children.find(e=>e.tag==='button')||null:q==='a[href]'?this.children.find(e=>e.tag==='link')||null:null}
  querySelectorAll(q){return q==='li.has'?groups:[]}
  addEventListener(k,f){(this.handlers[k]??=[]).push(f)}
  fire(k,extra={}){let ev={target:this,key:'',pointerType:'',relatedTarget:null,defaultPrevented:false,preventDefault(){this.defaultPrevented=true},...extra};for(let f of this.handlers[k]||[])f(ev);return ev}
  focus(){let previous=active;active=this;for(let g of groups){if(g.contains(previous))g.fire('focusout',{target:previous,relatedTarget:this});if(g.contains(this))g.fire('focusin',{target:this,relatedTarget:previous})}}
  after(el){let li=this.parentNode;el.parentNode=li;li.children.splice(li.children.indexOf(this)+1,0,el)}
 }
 const nav=new E('nav');for(let name of ['Collège','Lycée','Concours']){let li=new E('li'),a=new E('top',name),sub=new E('sub'),link=new E('link');li.parentNode=nav;li.children=[a,sub];a.parentNode=li;sub.parentNode=li;sub.children=[link];link.parentNode=sub;groups.push(li);nav.children.push(li)}
 const doc={get activeElement(){return active},createElement:t=>new E(t),getElementById:id=>groups.map(g=>g.querySelector(':scope>.sub')).find(n=>n.id===id)||null,addEventListener:(k,f)=>handlers[k]=f};
 const shown=li=>!li.classList.contains('lvl-dismissed')&&(li.classList.contains('open')||hover===li||(!li.classList.contains('college-split')&&li.contains(active)));
 const ctx={document:doc,window:{matchMedia:true},matchMedia:()=>({matches:touch}),requestAnimationFrame:f=>f(),getComputedStyle:sub=>({display:shown(sub.parentNode)?'block':'none'})};
 vm.runInNewContext(code+'\nbind(nav)',{...ctx,nav});
 const control=li=>li.querySelector(':scope>.college-toggle')||li.querySelector(':scope>a.l');
 return {groups,control,shown,active:()=>active,enter(li){hover=li;li.fire('pointerenter',{pointerType:'mouse'})},leave(li){hover=null;li.fire('pointerleave',{pointerType:'mouse'})},escape(){let e={key:'Escape',defaultPrevented:false,preventDefault(){this.defaultPrevented=true}};handlers.keydown(e);return e.defaultPrevented}}
}
function state(f,li,on){assert.equal(f.shown(li),on);assert.equal(f.control(li).getAttribute('aria-expanded'),String(on))}
for(const touch of [false,true]){
 let f=fixture(touch);let [c,l,k]=f.groups;
 for(let g of f.groups){state(f,g,false);assert.equal(f.control(g).getAttribute('aria-controls'),g.querySelector(':scope>.sub').id)}
 let ly=f.control(l);ly.focus();state(f,l,true);assert.ok(f.escape());state(f,l,false);assert.equal(f.active(),ly);
 let down=l.fire('keydown',{target:ly,key:'ArrowDown'});assert.ok(down.defaultPrevented);state(f,l,true);assert.equal(f.active(),l.querySelector(':scope>.sub').querySelector('a[href]'));assert.ok(f.escape());state(f,l,false);assert.equal(f.active(),ly);
 f.control(k).focus();state(f,k,true);assert.equal(f.control(l).getAttribute('aria-expanded'),'false');assert.ok(f.escape());state(f,k,false);
 let cb=f.control(c);cb.focus();cb.fire('click');state(f,c,true);cb.fire('click');state(f,c,false);cb.fire('click');state(f,c,true);assert.ok(f.escape());state(f,c,false);
 let first=ly.fire('click',{pointerType:touch?'touch':'mouse'});assert.equal(first.defaultPrevented,touch);if(touch){state(f,l,true);assert.equal(ly.fire('click',{pointerType:'touch'}).defaultPrevented,false)}
}
let f=fixture(false),[c,l]=f.groups;f.enter(c);state(f,c,true);assert.equal(f.escape(),false);state(f,c,false);f.leave(c);f.enter(c);state(f,c,true);f.leave(c);state(f,c,false);
console.log('Navigation : focus, Échap, flèche bas, clic, survol et premier/second tap — OK');
