// Régression autonome : node tools/test-simulation-progression.js depuis le dépôt. Aucune donnée réelle.
const fs=require('fs'), vm=require('vm'), assert=require('assert/strict'), path=require('path');
const root=path.resolve(__dirname,'..');
const bank=JSON.parse(fs.readFileSync(process.env.QUIZ_TEST_BANK || path.join(root,'simulation/donnees/terminale-s2-maths.json')));
const script=process.env.QUIZ_TEST_SCRIPT || path.join(root,'simulation/simulation.js');
function load(file){
 const s=fs.readFileSync(file,'utf8');
 // Inject an export in the local test only; do not make a network request or alter the deployed code.
 const at=s.indexOf("fetch('donnees/catalogue.json?v='+V).then");
 assert(at>0);
 const src=s.slice(0,at)+"globalThis.test={E,noter,finir,quiz,bilan,jour,notes,serieAffichee};})();";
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
 const storage={};
 const ctx={document:{getElementById:()=>M,createElement:t=>new Node(t),head:new Node('head')},localStorage:{getItem:k=>storage[k]||null,setItem:(k,v)=>storage[k]=v},window:{scrollTo(){}},location:{hash:'#quiz'},history:{replaceState(n,u,h){ctx.location.hash=h}},setInterval:()=>1,clearInterval(){},fetch(){throw Error('network called')},console};
 vm.createContext(ctx);vm.runInContext(src,ctx);
 return {api:ctx.test,renderRoot:M,storage};
}
function walk(n,fn){if(typeof n==='string')return;fn(n);for(const x of n.children||[])walk(x,fn)}
function find(root,text){let out;walk(root,n=>{if(n.tagName==='button'&&n.textContent===text)out=n});return out}
function start(file){
 const {api:a,renderRoot:m,storage}=load(file), d=bank, c=d.chapitres[0], all=d.chapitres.flatMap(x=>x.q);
 const questions=all.slice(0,20);
 for(const q of c.q)a.notes(d.id)[q.id]=[1,100];
 a.E.b={[d.id+'/'+c.id]:[c.titre,d.matiere,100]};
 a.E.j={d:a.jour(1),n:1,m:1};
 a.E.quiz={id:d.id,chap:null,titre:'Épreuve blanche',l:questions.map(q=>q.id),n:20,i:0,r:{},essais:{},fin:Date.now()+30*60*1000};
 return {a,d,c,qs:questions,m,storage};
}
function snapshot(s){const {a,c,d}=s;return {mastery:a.bilan(d.id,c.q).ok,days:a.E.j.n,badge:!!a.E.b[d.id+'/'+c.id],score:a.E.h.at(-1)?.s,denom:a.E.h.at(-1)?.n}}
function expiration(file){
 const x=start(file);x.a.E.quiz.fin=Date.now()-1;
 x.a.quiz(x.d);return snapshot(x);
}
function pass(file){
 const x=start(file);x.a.quiz(x.d);
 const btn=find(x.m,'Passer cette question');assert(btn,'pass button');btn.onclick();
 const out=snapshot(x);assert.equal(x.a.E.quiz.r[x.qs[0].id][0],0);assert.equal(x.a.E.quiz.r[x.qs[0].id][1],null);
 x.a.finir(x.d);
 return {immediate:out,final:snapshot(x)};
}
function realAnswer(file,index,ok){
 const x=start(file),q=x.qs[0],z=x.a.E.quiz;z.r[q.id]=[ok?1:0,index];x.a.noter(z,q,ok);x.a.finir(x.d);return {...snapshot(x),saved:JSON.parse(x.storage['abs-simulation']).p[x.d.id][q.id][0]}
}

const after=expiration(script), skipped=pass(script), right=realAnswer(script,0,true),
 wrong=realAnswer(script,1,false), numericZero=realAnswer(script,'0',true);
assert.deepEqual(after,{mastery:15,days:1,badge:true,score:0,denom:20});
assert.equal(skipped.immediate.mastery,15);assert.equal(skipped.immediate.days,1);assert.equal(skipped.immediate.badge,true);
assert.deepEqual(skipped.final,{mastery:15,days:1,badge:true,score:0,denom:20});
assert.deepEqual(right,{mastery:15,days:2,badge:true,score:1,denom:20,saved:1});
assert.deepEqual(wrong,{mastery:14,days:2,badge:true,score:0,denom:20,saved:0});
assert.equal(numericZero.saved,1);assert.equal(numericZero.days,2);
console.log('OK : expiration, saut, réponse index 0, erreur réelle, chaîne "0", badge, stockage et note.');

const {api:nav}=load(script);
const l2={classe:'Première',series:'L2'}, commun={classe:'Première',series:'S1 S2 L1 L2'}, cm2={classe:'CM2'};
const fakeChoice=(classe,serie)=>{nav.E.choix={classe,serie};};
fakeChoice('Terminale','S2');assert.equal(nav.serieAffichee(l2),'L2');assert.equal(nav.serieAffichee(commun),'S1 / S2 / L’1 / L2');
fakeChoice('Première','S2');assert.equal(nav.serieAffichee(l2),'L2');assert.equal(nav.serieAffichee(commun),'S2');
fakeChoice('Première','L’1');assert.equal(nav.serieAffichee(commun),'L’1');
fakeChoice('Première','L1');assert.equal(nav.serieAffichee(commun),'L’1');
fakeChoice('Première','L2');assert.equal(nav.serieAffichee(l2),'L2');assert.equal(nav.serieAffichee(cm2),'');
fakeChoice('Seconde','S');assert.equal(nav.serieAffichee({classe:'Seconde',series:'S L'}),'S');
fakeChoice('Seconde','L');assert.equal(nav.serieAffichee({classe:'Seconde',series:'L'}),'L');
nav.E.choix={};assert.equal(nav.serieAffichee(l2),'L2');assert.equal(nav.serieAffichee(commun),'S1 / S2 / L’1 / L2');
assert.deepEqual(nav.E.choix,{});
console.log('OK : 12 cas de série affichée, sélection, lien direct, série commune, L’1 et CM2.');
