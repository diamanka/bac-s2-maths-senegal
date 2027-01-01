const assert=require('node:assert/strict'),vm=require('node:vm'),fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'..','site-nav.js'),'utf8');
const code=src.slice(src.indexOf('function skipToContent(){'),src.indexOf('function run(){\n if((framed&&!qaFrame)||redir)return;'));
function fixture({id='',landmarks=1,hidden=false,duplicate=false,existing=false,collision=false,tabindex=null}={}){
 let link=null,focused=false,scrolled=false;
 const hash='#exercices';
 const main={id,attrs:tabindex===null?{}:{tabindex},
   closest:()=>hidden?{}:null,getClientRects:()=>hidden?[]:[{}],
   contains:()=>false,hasAttribute:k=>k in main.attrs,setAttribute:(k,v)=>main.attrs[k]=v,
   focus:()=>focused=true,scrollIntoView:()=>scrolled=true};
 const old={textContent:'Aller au contenu',getAttribute:k=>k==='href'?'#'+id:null};
 const nodes=landmarks===1?[main]:landmarks===0?[]:[main,{}];
 const body={firstChild:{nav:true},insertBefore:(el,ref)=>{assert.equal(ref,body.firstChild);link=el}};
 const document={body,querySelector:q=>q==='.lvl-skip'?link:null,querySelectorAll:q=>{
   if(q==='main,[role="main"]')return nodes;
   if(q==='[id]')return duplicate?[main,{id}]:[main];
   if(q==='a[href^="#"]')return existing?[old]:[];
   return [];
 },getElementById:value=>collision&&value==='annales-contenu'?{}:null,
 createElement:()=>({addEventListener:(k,cb)=>{assert.equal(k,'click');thisClick=cb}})};
 let thisClick;
 const context={document,location:{hash},encodeURIComponent};
 vm.runInNewContext(code+'\nskipToContent()',context);
 return {main,body,link,hash:()=>context.location.hash,runAgain:()=>vm.runInNewContext(code+'\nskipToContent()',context),click:()=>{let e={prevented:false,preventDefault(){this.prevented=true}};thisClick(e);return e.prevented},focused:()=>focused,scrolled:()=>scrolled};
}
for(const opts of [{},{id:'sim'},{id:'top',tabindex:'0'},{collision:true},{id:'contenu principal'}]){
 let f=fixture(opts);assert.equal(f.link.textContent,'Aller directement au contenu');assert.equal(f.link.className,'lvl-skip');assert.equal(f.link.href,'#'+encodeURIComponent(f.main.id));assert.equal(f.main.attrs.tabindex,opts.tabindex??'-1');assert.ok(f.click());assert.ok(f.focused());assert.ok(f.scrolled());assert.equal(f.hash(),'#exercices');let a=f.link;f.runAgain();assert.equal(a,f.link);if(opts.collision)assert.equal(f.main.id,'annales-contenux');
}
for(const opts of [{landmarks:0},{landmarks:2},{hidden:true},{id:'main',duplicate:true},{id:'main',existing:true}]){
 let f=fixture(opts);assert.equal(f.link,null);
}
console.log('Lien de contournement : cible, focus, fragment préservé, 5 exclusions — OK');
