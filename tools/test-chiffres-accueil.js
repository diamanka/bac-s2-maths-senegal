/* Contrat de lecture du bloc calculé au déploiement, hors navigateur. */
const assert=require("node:assert/strict"), fs=require("node:fs"), vm=require("node:vm"), path=require("node:path");
const source=fs.readFileSync(path.resolve(__dirname,"../accueil-prototype.js"),"utf8");
const match=source.match(/  function statsPrecalculees\(table\) \{[\s\S]*?\n  \}/);
assert.ok(match);
assert.ok(source.includes('if (!table || statsPrecalculees(table)) return;\n    var years'));
const keys=["cfee","bac","s1","s2","l1","l2","bfem","concours","total"];
const make=()=>{
  const rows=Object.fromEntries(keys.map(k=>[k,{sujets:5,sujetsCorriges:4,corriges:6}]));
  rows.total={sujets:20,sujetsCorriges:16,corriges:24};
  const cov=Object.fromEntries(["s1","s2","l1","l2","all"].map(k=>[k,{slots:5,covered:4}]));
  return {version:1,rows,cov};
};
const run=(payload)=>{
  const emitted=[],attr={},cov=[],stats={textContent:"initial"};
  const doc={
    getElementById(id){return id==="ap-stats-precalcule"?(payload===undefined?null:{textContent:payload}):stats;},
    querySelector(s){return s;}
  };
  const ctx=vm.createContext({document:doc,statsSetRow:(key,value)=>emitted.push([key,value]),statsSetCov:(...args)=>cov.push(args)});
  const fn=vm.runInContext(match[0]+"\nstatsPrecalculees",ctx);
  const ok=fn({querySelector:s=>s,setAttribute:(k,v)=>attr[k]=v});
  return {ok,emitted,attr,cov,stats};
};
const good=run(JSON.stringify(make()));
assert.equal(good.ok,true);assert.equal(good.emitted.length,9);assert.equal(good.cov.length,5);assert.deepEqual(good.attr,{"data-live":"1","data-source":"publication"});
for(const mutate of [x=>{x.version=2},x=>{delete x.rows.bac},x=>{x.rows.total.sujets++},x=>{x.rows.s1.sujetsCorriges=6},x=>{x.rows.s1.sujets=-1},x=>{x.cov.all.covered=8},x=>{x.rows.bac.corriges="6"}]){
 const x=make();mutate(x);const r=run(JSON.stringify(x));assert.equal(r.ok,false);assert.equal(r.emitted.length,0);
}
for(const bad of [undefined,"[","null"])assert.equal(run(bad).ok,false);
console.log("OK : bloc valide, neuf lignes, couverture ; dix cas de repli sans affichage partiel.");
