/* Contrôle du tirage et de sa persistance sans modifier les données d'un élève.
 * node tools/test-simulation-tirage.js [script-avant] [banques...]
 * Les banques sont en simulation/donnees. On vérifie les grandes banques et
 * deux témoins, avec 200 sessions à aléa déterministe par grande banque.
 */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const root=path.resolve(__dirname,'..');
const script=process.env.QUIZ_TEST_SCRIPT||path.join(root,'simulation/simulation.js');
const banks=process.argv.slice(3).length?process.argv.slice(3):[
 'cinquieme-geographie','cinquieme-histoire','premiere-geographie','premiere-s-physique','premiere-s1-svt','premiere-s2-svt',
 'quatrieme-francais','quatrieme-geographie','quatrieme-histoire','seconde-francais','seconde-histoire','seconde-s-physique','sixieme-histoire',
 'terminale-histoire','terminale-s2-maths'];
function rng(seed){return()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}}
function load(file,seed,storage={},now=1700000000000){
 const s=fs.readFileSync(file,'utf8'),at=s.indexOf("fetch('donnees/catalogue.json?v='+V).then");
 assert(at>0);
 const src=s.slice(0,at)+"globalThis.test={E,demarrer,quiz,finir,notes,bilan,jour};})();";
 class Node{
   constructor(tag){this.tagName=tag;this.children=[];this.style={};this.dataset={};this.classList={add(){}};this.textContent='';}
   append(...xs){this.children.push(...xs);}
   prepend(...xs){this.children.unshift(...xs);}
   setAttribute(k,v){this[k]=v;}
   replaceChildren(...xs){this.children=xs;}
   querySelector(){return null}
   querySelectorAll(){return []}
   focus(){}
 }
 const M=new Node('main');M.dataset.v='test';
 const math=Object.create(Math);math.random=rng(seed);
 class Clock extends Date{static now(){return now}}
 const ctx={Math:math,Date:Clock,document:{getElementById:()=>M,createElement:t=>new Node(t),head:new Node('head')},
 localStorage:{getItem:k=>storage[k]||null,setItem:(k,v)=>storage[k]=v},
 window:{scrollTo(){}},location:{hash:''},history:{replaceState(n,u,h){ctx.location.hash=h}},
 setInterval:()=>1,clearInterval(){},fetch(){throw Error('network called')},console};
 vm.createContext(ctx);vm.runInContext(src,ctx);
 return {a:ctx.test,storage,root:M};
}
const plain=x=>JSON.parse(JSON.stringify(x));
function start(file,bank,seed,storage={},now=1700000000000){
 const x=load(file,seed,storage,now);
 x.a.demarrer(bank,null);
 const q=plain(x.a.E.quiz);
 assert.equal(q.l.length,20);
 assert.equal(new Set(q.l).size,20);
 assert.equal(q.fin-now,1800000);
 return {...x,q};
}
for(const id of banks){
 const d=JSON.parse(fs.readFileSync(path.join(root,'simulation/donnees',id+'.json')));
 const owners=new Map(d.chapitres.flatMap(c=>c.q.map(q=>[q.id,c.id])));
 const count=d.chapitres.length,seen=new Set(),previous=new Set();
 if(count>20){
  for(let i=0;i<200;i++){
   const x=start(script,d,12345+i*1234567),chapters=new Set(x.q.l.map(q=>owners.get(q)));
   assert.equal(chapters.size,20);
   for(const c of chapters)seen.add(c);
   if(process.argv[2])for(const q of start(process.argv[2],d,12345+i*1234567).q.l)previous.add(owners.get(q));
  }
  assert.equal(seen.size,count,id);
  if(process.argv[2])assert.equal(previous.size,20,id);
  console.log(id,previous.size||'?', '→',seen.size,'/',count,'; 200 épreuves de 20 questions distinctes');
 }else{
  const x=start(script,d,767);
  assert.equal(new Set(x.q.l.map(q=>owners.get(q))).size,count);
  if(process.argv[2])assert.deepEqual(x.q.l,start(process.argv[2],d,767).q.l);
  console.log(id,count,'/',count,'; tirage témoin préservé');
 }
}
// Reprise : chargement d'un état stocké, même liste, score et échéance ; expiration sans planifier un nouveau tirage.
const d=JSON.parse(fs.readFileSync(path.join(root,'simulation/donnees/premiere-s2-svt.json')));
// Seuil de 20 : tirer un chapitre de chacun des vingt, sans modifier l'ancien ordre.
const seuil={...d,chapitres:d.chapitres.slice(0,20)};
const exact=start(script,seuil,2468);
assert.equal(new Set(exact.q.l.map(q=>seuil.chapitres.find(c=>c.q.some(x=>x.id===q)).id)).size,20);
if(process.argv[2])assert.deepEqual(exact.q.l,start(process.argv[2],seuil,2468).q.l);
// Banque fictive avec références de nombres différents : aucun chapitre n'est exclu.
const poids={...d,chapitres:d.chapitres.map((c,i)=>({...c,bac:Array(i).fill([2025,"fictif"])}))};
const couv=new Set();
for(let i=0;i<200;i++)for(const q of start(script,poids,12345+i*1234567).q.l)couv.add(poids.chapitres.find(c=>c.q.some(x=>x.id===q)).id);
assert.equal(couv.size,35);
console.log('Seuil exact de 20 inchangé ; 35/35 également avec références fictives inégales.');
const x=start(script,d,98765),original=plain(x.a.E.quiz);
const resume=load(script,5555,x.storage,1700000050000);
assert.deepEqual(plain(resume.a.E.quiz),original);
assert.equal(resume.a.E.quiz.fin-1700000050000,1750000);
resume.a.quiz(d);assert.deepEqual(plain(resume.a.E.quiz),original);
const expired=load(script,5555,x.storage,1700001800001);expired.a.quiz(d);
assert.equal(expired.a.E.h.at(-1).s,0);assert.equal(expired.a.E.h.at(-1).n,20);
assert.equal(Object.keys(expired.a.notes(d.id)).length,0);
console.log('Reprise : liste et terme préservés, expiration 0/20 sans progression fictive.');
