/* Vérifie le contrat « sujet réel » du tirage sans modifier le catalogue.
 * Usage : node tools/test-accueil-tirage.js [accueil-parcours.json publié]
 */
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const vm=require("node:vm");
const source=fs.readFileSync(path.resolve(__dirname,"../accueil-prototype.js"),"utf8");
const match=source.match(/  function sujetEligibleAuTirage\(item, classe, serie\) \{[\s\S]*?\n  \}/);
assert.ok(match);
assert.ok(source.includes("return sujetEligibleAuTirage(item, randomNiveau.value, randomSerie.value);"));
const eligible=vm.runInNewContext(match[0]+"\nsujetEligibleAuTirage");
const item=(t,classe="cfee",serie="cfee")=>({t,classe,serie,u:"sujet.pdf"});
const cases=[
 ["CM2 – CFEE 2022 — entraînement complémentaire",false],
 ["CFEE — ENTRAINEMENT COMPLEMENTAIRE",false],
 ["CFEE — entraînement   complémentaire",false],
 ["CFEE 2022 — contrôle des compétences",true],
 ["CFEE 2023 — sujet transcrit",true],
 ["BFEM 2025 — session normale",true],
 ["Bac 2023 — remplacement",true],
 ["Français · BFEM 2023 — Dictée · Références du texte",false],
 ["CREM · 2015–2021 — Références des dictées de présélection",false],
 ["BFEM — REFERENCES DU TEXTE",false],
 ["Français · BFEM 2021 — Dictée · 1er groupe",true],
 ["CFEE 2016 — copie partielle",true]
];
for(const [title,ok] of cases)assert.equal(eligible(item(title),"cfee","cfee"),ok,title);
assert.equal(eligible(item("Bac 2025","terminale","s1"),"terminale","s2"),false);
assert.equal(eligible(item("BFEM","bfem","bfem"),"cfee","cfee"),false);
assert.equal(eligible(item("Bac 2025","terminale","s1"),"terminale","s1"),true);
console.log("15 cas de test unitaires réussis.");
if(process.argv[2]){
 const d=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
 let removed=[],count=0;
 for(const [key,items] of Object.entries(d.sujets)){
   const [c,s]=key.split("/");
   const before=items.filter(x=>x.classe===c&&x.serie===s);
   const after=before.filter(x=>eligible(x,c,s));
   count+=after.length;
   removed.push(...before.filter(x=>!eligible(x,c,s)).map(x=>({key,t:x.t,u:x.u})));
 }
 console.log("Corpus éligible :",count,"; exclusions :",removed);
 assert.ok(removed.every(x=>/\b(?:entrainement\s+complementaire|references\s+du\s+texte|references\s+des\s+dictees\s+de\s+preselection)\b/.test(x.t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,""))));
}
