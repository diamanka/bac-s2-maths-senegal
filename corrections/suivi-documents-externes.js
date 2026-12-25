(() => {
  const valid = new Map([
    ["deja", "Déjà sur le site"], ["integre", "Intégré"],
    ["ecarte", "Non retenu"], ["bloque", "À revérifier"]
  ]);
  async function init() {
    const rows = [...document.querySelectorAll("tbody tr")].filter(r => r.querySelector("td.url a"));
    if (!rows.length) return;
    let states = Object.create(null), ready = false;
    try {
      const file = await fetch(new URL("suivi-documents-externes.json", location.href), {cache:"no-cache"});
      if (!file.ok) throw new Error("Suivi indisponible");
      states = Object.assign(states, (await file.json()).liens);
      ready = true;
    } catch (e) { /* Ne pas confondre un suivi indisponible avec un lien traité. */ }
    const summary = document.createElement("p");
    summary.id = "etat-suivi";
    const style = document.createElement("style");
    style.textContent = ".suivi-source{display:block;margin-top:.35rem;color:#36435a;font:600 .85rem/1.35 system-ui}.suivi-source[data-etat=deja],.suivi-source[data-etat=integre]{color:#14532d}.suivi-source[data-etat=ecarte]{color:#744410}";
    style.textContent += ".suivi-table{max-width:100%;overflow-x:auto}.suivi-table:focus-visible{outline:2px solid #174c89}";
    document.head.append(style);
    for (const [i, table] of [...document.querySelectorAll("table")].entries()) {
      if (!table.querySelector("td.url a")) continue;
      const wrap = document.createElement("div");
      wrap.className = "suivi-table";
      wrap.tabIndex = 0;
      wrap.setAttribute("role", "region");
      wrap.setAttribute("aria-label", "Tableau des documents externes " + (i + 1));
      table.before(wrap);
      wrap.append(table);
    }
    const total = new Set(), done = new Set();
    for (const row of rows) {
      const external = row.querySelector("td.url a");
      const key = external.getAttribute("href") || external.dataset.source;
      const entry = states[key];
      const status = valid.has(entry?.etat) ? entry.etat : "";
      const badge = document.createElement("small");
      badge.className = "suivi-source";
      if (status) badge.dataset.etat = status;
      badge.textContent = valid.get(status) || (ready ? "À vérifier" : "Suivi indisponible");
      if (entry?.motif) badge.append(document.createTextNode(" · " + entry.motif));
      if ((status === "deja" || status === "integre") && typeof entry.local === "string" && /^\.\.\/[a-zA-Z0-9._/-]+(?:#page=[1-9][0-9]*)?$/.test(entry.local) && !entry.local.slice(3).includes("..")) {
        const link = document.createElement("a");
        link.href = entry.local;
        link.textContent = "Ouvrir sur notre site";
        badge.append(document.createTextNode(" · "), link);
      }
      external.closest("td").append(badge);
      total.add(key);
      if (["deja","integre","ecarte"].includes(status)) done.add(key);
    }
    summary.textContent = ready ? done.size + " lien(s) traité(s) sur " + total.size + " adresses distinctes." : "Suivi momentanément indisponible. Les liens sources restent accessibles.";
    document.querySelector("h1").after(summary);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, {once:true});
  else init();
})();
