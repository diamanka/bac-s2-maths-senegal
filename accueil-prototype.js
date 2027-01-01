/* Prototype accueil — script propre à cette page. */
(function () {
  var LIVE = "https://diamanka.github.io/bac-s2-maths-senegal/";
  var preview = !/diamanka\.github\.io$/i.test(location.hostname);

  function hrefFor(u) {
    if (!u) return LIVE;
    if (/^https?:/i.test(u)) return u;
    return preview ? LIVE + u.replace(/^\//, "") : u;
  }

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (text != null) n.textContent = text;
    return n;
  }

  /* Liens internes : sur l'aperçu de branche, pointer vers le site en ligne. */
  if (preview) {
    document.querySelectorAll("a[href]").forEach(function (a) {
      var h = a.getAttribute("href");
      if (!h || /^(https?:|mailto:|tel:|#)/i.test(h)) return;
      a.setAttribute("href", LIVE + h.replace(/^\.\//, ""));
    });
    document.querySelectorAll("form[action]").forEach(function (f) {
      var h = f.getAttribute("action");
      if (!h || /^(https?:|mailto:|tel:|#)/i.test(h)) return;
      f.setAttribute("action", LIVE + h.replace(/^\.\//, ""));
    });
    document.querySelectorAll("link[rel='manifest'], link[rel='icon'], link[rel='apple-touch-icon']").forEach(function (l) {
      var h = l.getAttribute("href");
      if (h && !/^https?:/i.test(h)) l.setAttribute("href", LIVE + h);
    });
  }

  var niveau = document.getElementById("ap-niveau");
  var serie = document.getElementById("ap-serie");
  var matiere = document.getElementById("ap-matiere");
  var go = document.getElementById("ap-go");
  var status = document.getElementById("ap-status");
  var randomBtn = document.getElementById("ap-random");
  var randomOut = document.getElementById("ap-random-out");
  var randomNiveau = document.getElementById("ap-random-niveau");
  var randomSerie = document.getElementById("ap-random-serie");
  var data = null;

  function fillSelect(select, items, placeholder) {
    select.innerHTML = "";
    var opt = el("option", { value: "" }, placeholder);
    select.appendChild(opt);
    items.forEach(function (item) {
      select.appendChild(el("option", { value: item.id }, item.label));
    });
  }

  function niveauById(id) {
    if (!data || !id) return null;
    return data.niveaux.find(function (n) { return n.id === id; }) || null;
  }
  function currentNiveau() { return niveauById(niveau.value); }
  function currentSerie() {
    var n = currentNiveau();
    if (!n) return null;
    return n.series.find(function (s) { return s.id === serie.value; }) || null;
  }
  function currentMatiere() {
    var s = currentSerie();
    if (!s) return null;
    return s.matieres.find(function (m) { return m.u === matiere.value; }) || null;
  }

  function setSeriesControl(select, n, selectedId) {
    if (!n) {
      fillSelect(select, [], "Série");
      select.disabled = true;
      select.classList.remove("ap-greyed");
      return;
    }
    if (n.series.length === 1) {
      select.innerHTML = "";
      select.appendChild(el("option", { value: n.series[0].id }, "Toutes"));
      select.value = n.series[0].id;
      select.disabled = true;
      select.classList.add("ap-greyed");
      return;
    }
    fillSelect(select, n.series.map(function (s) { return { id: s.id, label: s.label }; }), "Série");
    select.disabled = false;
    select.classList.remove("ap-greyed");
    if (selectedId && n.series.some(function (s) { return s.id === selectedId; })) select.value = selectedId;
  }

  function updateGo() {
    var m = currentMatiere();
    var s = currentSerie();
    var n = currentNiveau();
    var premiere = n && n.id === "premiere";
    var seconde = n && ["seconde","sixieme","cinquieme","quatrieme"].indexOf(n.id) !== -1;
    go.textContent = premiere ? "Voir les fiches et exercices" : seconde ? "Voir la page" : "Voir les sujets";
    if (m) {
      go.href = hrefFor(m.u);
      go.setAttribute("aria-disabled", "false");
      status.textContent = premiere ? "Ouvre les fiches et exercices de " + m.label + "." : seconde ? "Ouvre la page de " + m.label + "." : "Ouvre les sujets de " + m.label + ".";
    } else if (s && matiere.options.length <= 1) {
      go.href = hrefFor(s.u);
      go.setAttribute("aria-disabled", "false");
      status.textContent = "Ouvre la page de " + s.label + ".";
    } else {
      go.removeAttribute("href");
      go.setAttribute("aria-disabled", "true");
      status.textContent = "Choisissez la classe, la série, puis la matière.";
    }
  }

  function fillMatieres() {
    var s = currentSerie();
    matiere.disabled = !s;
    var mats = s ? s.matieres.map(function (m) { return { id: m.u, label: m.label }; }) : [];
    fillSelect(matiere, mats, "Matière");
    if (currentNiveau() && currentNiveau().id === "cfee" && mats.length === 1) matiere.value = mats[0].id;
    updateGo();
  }

  function clearDraw() {
    if (randomOut) randomOut.innerHTML = "";
  }

  function syncRandomFromFinder() {
    if (!data || !randomNiveau) return;
    var n = currentNiveau();
    if (!n) return;
    /* Le tirage propose le CM2–CFEE, Troisième, Terminale et Concours : les autres classes de « Je suis en… » ne le modifient pas. */
    if (!Array.prototype.some.call(randomNiveau.options, function (o) { return o.value === n.id; })) return;
    randomNiveau.value = n.id;
    setSeriesControl(randomSerie, n, serie.value);
    clearDraw();
  }

  function onNiveau() {
    var n = currentNiveau();
    matiere.disabled = true;
    fillSelect(matiere, [], "Matière");
    setSeriesControl(serie, n, "");
    if (n && n.series.length === 1) {
      fillMatieres();
    } else {
      updateGo();
    }
    syncRandomFromFinder();
  }
  function onSerie() {
    fillMatieres();
    syncRandomFromFinder();
  }

  function pageForRandom() {
    var n = niveauById(randomNiveau.value);
    if (!n) return "";
    var s = n.series.find(function (item) { return item.id === randomSerie.value; });
    if (s && s.u) return s.u;
    if (n.series.length === 1 && n.series[0].u) return n.series[0].u;
    if (n.id === "cfee") return "college/cfee/";
    if (n.id === "bfem") return "college/bfem/";
    if (n.id === "seconde") return "lycee/seconde/";
    if (n.id === "premiere") return "lycee/premiere/";
    if (n.id === "terminale") return "bac.html";
    if (n.id === "concours") return "concours/";
    return "";
  }

  function drawKey() {
    if (!randomNiveau.value || !randomSerie.value) return "";
    return randomNiveau.value + "/" + randomSerie.value;
  }

  niveau.addEventListener("change", onNiveau);
  serie.addEventListener("change", onSerie);
  matiere.addEventListener("change", updateGo);
  go.addEventListener("click", function (e) {
    if (go.getAttribute("aria-disabled") === "true") e.preventDefault();
  });

  randomNiveau.addEventListener("change", function () {
    var n = niveauById(randomNiveau.value);
    setSeriesControl(randomSerie, n, "");
    clearDraw();
  });
  randomSerie.addEventListener("change", clearDraw);

  // Les entraînements et références bibliographiques restent au catalogue, hors tirage.
  function sujetEligibleAuTirage(item, classe, serie) {
    var titre = (item.t || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    return item.classe === classe && item.serie === serie && !/\b(?:entrainement\s+complementaire|references\s+du\s+texte|references\s+des\s+dictees\s+de\s+preselection)\b/.test(titre);
  }

  randomBtn.addEventListener("click", function () {
    if (!data) {
      randomOut.textContent = "La liste des sujets n’a pas pu être chargée.";
      return;
    }
    if (!randomNiveau.value) {
      randomOut.textContent = "Choisissez une classe avant de tirer un sujet.";
      return;
    }
    var n = niveauById(randomNiveau.value);
    if (n && n.series.length === 1) randomSerie.value = n.series[0].id;
    if (!randomSerie.value) {
      randomOut.textContent = "Choisissez une série avant de tirer un sujet.";
      return;
    }
    var key = drawKey();
    var list = (data.sujets[key] || []).filter(function (item) {
      return sujetEligibleAuTirage(item, randomNiveau.value, randomSerie.value);
    });
    randomOut.innerHTML = "";
    if (!list.length) {
      var label = n ? n.label : "cette classe";
      var s = n && n.series.find(function (item) { return item.id === randomSerie.value; });
      if (s && n.series.length > 1) label = s.label;
      randomOut.appendChild(document.createTextNode("Aucun sujet d’examen n’est disponible pour " + label + ". "));
      var page = pageForRandom();
      if (page) {
        randomOut.appendChild(el("a", { href: hrefFor(page) }, (n && n.series.length > 1 ? "Voir la page de cette série" : "Voir la page de cette classe")));
        randomOut.appendChild(document.createTextNode("."));
      }
      return;
    }
    var pick = list[Math.floor(Math.random() * list.length)];
    var a = el("a", { href: hrefFor(pick.u) }, pick.t);
    randomOut.appendChild(document.createTextNode("Sujet tiré : "));
    randomOut.appendChild(a);
  });

  fetch("accueil-parcours.json").then(function (r) {
    if (!r.ok) throw new Error("parcours");
    return r.json();
  }).then(function (d) {
    data = d;
    fillSelect(niveau, d.niveaux.map(function (n) { return { id: n.id, label: n.label }; }), "Je suis en…");
    niveau.disabled = false;
    /* Sujet au hasard : CM2 (CFEE), Troisième (BFEM), Terminale et Concours (demande d'Ousmane, 26/12/2026). « Je suis en… » garde toutes les classes. */
    var tirageIds = ["cfee", "bfem", "terminale", "concours"];
    fillSelect(randomNiveau, d.niveaux.filter(function (n) { return tirageIds.indexOf(n.id) !== -1; }).map(function (n) { return { id: n.id, label: n.label }; }), "Classe");
    randomNiveau.disabled = false;
    setSeriesControl(serie, null, "");
    setSeriesControl(randomSerie, null, "");
    updateGo();
  }).catch(function () {
    status.textContent = "Le choix guidé est indisponible. Utilisez le menu ou la recherche.";
    randomOut.textContent = "Le tirage de sujet est indisponible. Le menu de navigation reste accessible.";
  });

  /* Le fil d'actualités est dans fil-actualites.js. */

  /* Statistiques : catalogues HTML régénérés à chaque déploiement Pages. */
  function statsText(el) {
    return (el && el.textContent ? el.textContent : "").replace(/\s+/g, " ").trim();
  }
  function statsFmt(n) {
    return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "\u202f");
  }
  function statsPct(part, whole) {
    if (!whole) return "—";
    return Math.round((100 * part) / whole) + " %";
  }
  function statsSections(doc) {
    return Array.prototype.slice.call(doc.querySelectorAll("section[id]"));
  }
  function statsSerieMatiere(id) {
    var series = ["s4-s5", "t1-t2", "s1a", "s2a", "s1", "s2", "s3", "s4", "s5", "l1", "l2", "la", "lar", "steg", "stidd", "f6"];
    for (var i = 0; i < series.length; i++) {
      if (id.indexOf(series[i] + "-") === 0) return { serie: series[i], matiere: id.slice(series[i].length + 1) };
    }
    return { serie: "", matiere: id };
  }
  function statsCards(section) {
    return Array.prototype.filter.call(section.querySelectorAll("details"), function (d) {
      return /\bann-card\b/.test(d.className || "");
    });
  }
  function statsLinks(card) {
    return Array.prototype.map.call(card.querySelectorAll("a"), function (a) { return statsText(a).toLowerCase(); });
  }
  function statsStatus(card) {
    var ok = card.querySelector(".ann-ok");
    var summary = card.querySelector("summary");
    return (statsText(ok) || statsText(summary)).toLowerCase();
  }
  function statsIsSubject(card) {
    var status = statsStatus(card);
    if (status.indexOf("pas de sujet") !== -1) return false;
    var links = statsLinks(card);
    var hasSujet = links.some(function (x) { return x.indexOf("sujet") === 0; });
    return !!statsText(card.querySelector(".ann-ok")) || hasSujet || status.indexOf("sujet seul") !== -1 || status.indexOf("pdf à retrouver") !== -1;
  }
  function statsHasCorrection(card) {
    if (card.querySelector(".ann-correction")) return true;
    if (statsStatus(card).indexOf("corrigé") !== -1) return true;
    return statsLinks(card).some(function (x) { return x.indexOf("corrigé") !== -1; });
  }
  function statsGroup(card) {
    var g = card.getAttribute("data-g") || "";
    var metas = Array.prototype.map.call(card.querySelectorAll(".ann-meta"), statsText).join(" | ").toLowerCase();
    var remp = metas.indexOf("remplacement") !== -1 || g === "3" || g === "4";
    if (remp) return "remp";
    if (g === "1") return "g1";
    return "autre";
  }

  function statsNormHref(href, year) {
    try {
      var abs = new URL(href, "https://diamanka.github.io/bac-s2-maths-senegal/annees/" + year + "/");
      return abs.pathname + (abs.search || "");
    } catch (e) {
      return href || "";
    }
  }
  function statsAnchors(card) {
    return Array.prototype.map.call(card.querySelectorAll("a[href]"), function (a) {
      return { label: statsText(a).toLowerCase(), href: a.getAttribute("href") || "" };
    });
  }
  function statsSubjectId(card, year, matiere, group) {
    var pdfs = [];
    var readers = [];
    statsAnchors(card).forEach(function (a) {
      if (a.label.indexOf("sujet") !== 0) return;
      var n = statsNormHref(a.href, year);
      if (/\.pdf$/i.test(n.split("?")[0])) pdfs.push(n);
      else readers.push(n);
    });
    if (pdfs.length) return "pdf:" + pdfs[0];
    var corr = card.querySelector(".ann-correction");
    var imgs = Array.prototype.filter.call(card.querySelectorAll("[data-images]"), function (el) {
      return !corr || !corr.contains(el);
    });
    if (imgs.length) return "img:" + (imgs[0].getAttribute("data-images") || "");
    if (readers.length) return "reader:" + readers[0];
    return "nofile:" + year + ":" + matiere + ":" + group;
  }
  function statsCorrId(card, year, matiere, group) {
    var pdfs = [];
    var pages = [];
    statsAnchors(card).forEach(function (a) {
      if (a.label.indexOf("figure") !== -1) return;
      var n = statsNormHref(a.href, year);
      var corrLabel = a.label.indexOf("corrig") !== -1;
      var corrPath = n.indexOf("/corrections/") !== -1 || /corrig/i.test(n);
      if (!corrLabel && !corrPath) return;
      if (/\.pdf$/i.test(n.split("?")[0])) pdfs.push(n);
      else if (/\.html?/i.test(n.split("?")[0]) && n.indexOf("sujets.html") === -1) pages.push(n);
    });
    if (pdfs.length) return "pdf:" + pdfs[0];
    if (pages.length) return "html:" + pages[0];
    var corr = card.querySelector(".ann-correction");
    if (corr) {
      var img = corr.querySelector("[data-images]");
      if (img) return "img:" + (img.getAttribute("data-images") || "");
    }
    return "nocorr:" + year + ":" + matiere + ":" + group;
  }

  function statsEmpty() {
    return { sujets: 0, sujetsCorriges: 0, corriges: 0 };
  }
  function statsAdd(bucket, subject, correction) {
    if (subject) bucket.sujets += 1;
    if (correction) bucket.corriges += 1;
    if (subject && correction) bucket.sujetsCorriges += 1;
  }
  function statsParseDoc(text) {
    return new DOMParser().parseFromString(text, "text/html");
  }
  async function statsFetch(path) {
    var res = await fetch(hrefFor(path), { credentials: "omit" });
    if (!res.ok) throw new Error(path + " " + res.status);
    return res.text();
  }
  function statsLinksFrom(doc, prefix) {
    var seen = {};
    var out = [];
    Array.prototype.forEach.call(doc.querySelectorAll("a[href]"), function (a) {
      var href = a.getAttribute("href") || "";
      var abs;
      try { abs = new URL(href, "https://diamanka.github.io/bac-s2-maths-senegal/" + prefix); } catch (e) { return; }
      var path = abs.pathname.replace(/^\/bac-s2-maths-senegal\//, "");
      if (path.indexOf(prefix) !== 0) return;
      var rest = path.slice(prefix.length).replace(/\/$/, "");
      if (!rest || rest.indexOf("/") !== -1) return;
      if (/liens-externes/i.test(path)) return;
      if (!/\/$/.test(path) && !/\.html?$/i.test(path)) path += "/";
      if (seen[path]) return;
      seen[path] = true;
      out.push(path);
    });
    return out;
  }
  function statsSetRow(row, bucket) {
    if (!row || !bucket) return;
    var s = row.querySelector('[data-k="sujets"]');
    var c = row.querySelector('[data-k="corriges"]');
    if (s) s.textContent = statsFmt(bucket.sujets);
    if (c) {
      var key = row.getAttribute("data-row") || "";
      var showPct = true;
      c.textContent = "";
      c.appendChild(document.createTextNode(statsFmt(bucket.corriges)));
      if (showPct) {
        c.appendChild(document.createTextNode(" "));
        var pct = document.createElement("span");
        pct.className = "ap-pct";
        pct.textContent = "(" + statsPct(bucket.sujetsCorriges, bucket.sujets) + ")";
        c.appendChild(pct);
      }
    }
  }
  function statsSetCov(row, covered, slots) {
    if (!row) return;
    var c = row.querySelector('[data-k="cov"]');
    var p = row.querySelector('[data-k="pct"]');
    if (c) c.textContent = statsFmt(covered) + " / " + statsFmt(slots);
    if (p) p.textContent = statsPct(covered, slots);
  }
  // Sur Cloudflare, ces mêmes compteurs sont calculés une fois au déploiement.
  // Le calcul historique sur les catalogues reste disponible en secours.
  function statsPrecalculees(table) {
    var elt = document.getElementById("ap-stats-precalcule");
    if (!elt) return false;
    var d;
    try { d = JSON.parse(elt.textContent); } catch (e) { return false; }
    var keys = ["cfee", "bac", "s1", "s2", "l1", "l2", "bfem", "concours", "total"];
    var champs = ["sujets", "sujetsCorriges", "corriges"];
    if (!d || d.version !== 1 || !d.rows || !d.cov) return false;
    if (!keys.every(function (k) {
      var row = d.rows[k];
      return row && champs.every(function (f) { return Number.isSafeInteger(row[f]) && row[f] >= 0; })
        && row.sujetsCorriges <= row.sujets;
    })) return false;
    var publics = ["cfee", "bac", "bfem", "concours"];
    if (!champs.every(function (f) {
      return d.rows.total[f] === publics.reduce(function (a, k) { return a + d.rows[k][f]; }, 0);
    })) return false;
    var seriesCov = ["s1", "s2", "l1", "l2", "all"];
    if (!seriesCov.every(function (k) {
      var cov = d.cov[k];
      return cov && Number.isSafeInteger(cov.slots) && Number.isSafeInteger(cov.covered)
        && cov.covered >= 0 && cov.slots >= cov.covered;
    })) return false;
    keys.forEach(function (k) { statsSetRow(table.querySelector('[data-row="' + k + '"]'), d.rows[k]); });
    seriesCov.forEach(function (k) {
      statsSetCov(document.querySelector('[data-cov="' + k + '"]'), d.cov[k].covered, d.cov[k].slots);
    });
    table.setAttribute("data-live", "1");
    table.setAttribute("data-source", "publication");
    var statsState = document.getElementById("ap-stats-state");
    if (statsState) statsState.textContent = "Chiffres calculés à partir des catalogues.";
    return true;
  }
  async function refreshStats() {
    var table = document.getElementById("ap-stats-table");
    if (!table || statsPrecalculees(table)) return;
    var years = [];
    for (var y = 1997; y <= 2026; y++) years.push("annees/" + y + "/");
    var yearHtml = await Promise.all(years.map(statsFetch));
    var bac = statsEmpty();
    var bacSujets = {};
    var bacCorriges = {};
    var bacSujetsCorriges = {};
    var bySerie = { s1: statsEmpty(), s2: statsEmpty(), l1: statsEmpty(), l2: statsEmpty() };
    var slots = {};
    yearHtml.forEach(function (html, idx) {
      var year = 1997 + idx;
      var doc = statsParseDoc(html);
      var secs = statsSections(doc).map(function (sec) {
        var parsed = statsSerieMatiere(sec.id || "");
        return { id: sec.id || "", serie: parsed.serie, matiere: parsed.matiere, el: sec };
      });
      var shared = {};
      secs.forEach(function (s) {
        if (s.serie === "s4-s5") shared[s.matiere] = true;
      });
      secs.forEach(function (s) {
        if ((s.serie === "s4" || s.serie === "s5") && shared[s.matiere]) return;
        statsCards(s.el).forEach(function (card) {
          var subject = statsIsSubject(card);
          var correction = statsHasCorrection(card);
          var group = card.getAttribute("data-g") || "";
          if (subject) {
            var sid = statsSubjectId(card, year, s.matiere, group);
            bacSujets[sid] = true;
            if (correction) bacSujetsCorriges[sid] = true;
          }
          if (correction) bacCorriges[statsCorrId(card, year, s.matiere, group)] = true;
          if (bySerie[s.serie]) statsAdd(bySerie[s.serie], subject, correction);
          if (bySerie[s.serie]) {
            var key = s.serie + "|" + s.matiere + "|" + year;
            if (!slots[key]) slots[key] = { serie: s.serie, g1: false, remp: false };
            if (subject) {
              var grp = statsGroup(card);
              if (grp === "g1") slots[key].g1 = true;
              if (grp === "remp") slots[key].remp = true;
            }
          }
        });
        if (bySerie[s.serie]) {
          var key2 = s.serie + "|" + s.matiere + "|" + year;
          if (!slots[key2]) slots[key2] = { serie: s.serie, g1: false, remp: false };
        }
      });
    });

    bac.sujets = Object.keys(bacSujets).length;
    bac.corriges = Object.keys(bacCorriges).length;
    bac.sujetsCorriges = Object.keys(bacSujetsCorriges).length;

    var bfem = statsEmpty();
    var bfemIndex = statsParseDoc(await statsFetch("college/bfem/"));
    var bfemPages = statsLinksFrom(bfemIndex, "college/bfem/");
    var bfemHtml = await Promise.all(bfemPages.map(statsFetch));
    bfemHtml.forEach(function (html) {
      var doc = statsParseDoc(html);
      Array.prototype.forEach.call(doc.querySelectorAll("details"), function (card) {
        if (!/\bann-card\b/.test(card.className || "")) return;
        var status = statsStatus(card);
        var correction = statsHasCorrection(card);
        var seul = status.indexOf("corrigé seul") !== -1;
        var subject = seul ? false : statsIsSubject(card);
        if (seul) {
          bfem.corriges += 1;
          return;
        }
        statsAdd(bfem, subject, correction);
      });
    });

    var concours = statsEmpty();
    var concIndex = statsParseDoc(await statsFetch("concours/"));
    var concPages = statsLinksFrom(concIndex, "concours/").filter(function (p) { return !/(^|\/)cfee(\/|$)/i.test(p); });
    var concHtml = await Promise.all(concPages.map(statsFetch));
    var cfee = statsEmpty();
    var cfeeDoc = statsParseDoc(await statsFetch("college/cfee/annales/"));
    Array.prototype.forEach.call(cfeeDoc.querySelectorAll("details.ann-card"), function (card) {
      statsAdd(cfee, statsIsSubject(card), statsHasCorrection(card));
    });
    concPages.forEach(function (path, idx) {
      var doc = statsParseDoc(concHtml[idx]);
      var bucket = concours;
      Array.prototype.forEach.call(doc.querySelectorAll("details"), function (card) {
        if (!/\bann-card\b/.test(card.className || "")) return;
        statsAdd(bucket, statsIsSubject(card), statsHasCorrection(card));
      });
    });

    var total = {
      sujets: cfee.sujets + bac.sujets + bfem.sujets + concours.sujets,
      corriges: cfee.corriges + bac.corriges + bfem.corriges + concours.corriges,
      sujetsCorriges: cfee.sujetsCorriges + bac.sujetsCorriges + bfem.sujetsCorriges + concours.sujetsCorriges
    };
    statsSetRow(table.querySelector('[data-row="cfee"]'), cfee);
    statsSetRow(table.querySelector('[data-row="bac"]'), bac);
    ["s1", "s2", "l1", "l2"].forEach(function (s) {
      statsSetRow(table.querySelector('[data-row="' + s + '"]'), bySerie[s]);
    });
    statsSetRow(table.querySelector('[data-row="bfem"]'), bfem);
    statsSetRow(table.querySelector('[data-row="concours"]'), concours);
    statsSetRow(table.querySelector('[data-row="total"]'), total);

    var cov = { s1: { slots: 0, covered: 0 }, s2: { slots: 0, covered: 0 }, l1: { slots: 0, covered: 0 }, l2: { slots: 0, covered: 0 } };
    Object.keys(slots).forEach(function (k) {
      var st = slots[k];
      cov[st.serie].slots += 1;
      if (st.g1 || st.remp) cov[st.serie].covered += 1;
    });
    var allSlots = 0, allCov = 0;
    ["s1", "s2", "l1", "l2"].forEach(function (s) {
      statsSetCov(document.querySelector('[data-cov="' + s + '"]'), cov[s].covered, cov[s].slots);
      allSlots += cov[s].slots;
      allCov += cov[s].covered;
    });
    statsSetCov(document.querySelector('[data-cov="all"]'), allCov, allSlots);
    table.setAttribute("data-live", "1");
    var statsState = document.getElementById("ap-stats-state");
    if (statsState) statsState.textContent = "Chiffres calculés à partir des catalogues.";
  }
  refreshStats().catch(function () {
    var statsState = document.getElementById("ap-stats-state");
    if (statsState) statsState.textContent = "Calcul temporairement indisponible. Les catalogues restent accessibles.";
  });

})();
