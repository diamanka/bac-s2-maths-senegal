/* Fil d'actualités partagé par l'accueil et actualites/ (données : accueil-fil.json).
   Accueil : dates limites, 3 nouveautés du site, actualités qui défilent (bouton Pause). Page : tout le fil, fixe.
   Demande d'Ousmane, 26/12/2026 : garder les trois blocs ; seul « Actualités » défile. */
(function () {
  "use strict";
  var racine = document.currentScript.getAttribute("data-racine") || "";
  var urgent = document.getElementById("fa-urgent");
  var nouveau = document.getElementById("fa-nouveau");
  var actu = document.getElementById("fa-actu");
  if (!actu) return;
  var complet = actu.hasAttribute("data-complet");
  var CAT = { concours: "Concours", universites: "Université", education: "École", site: "Nouveau sur le site", autres: "Autre" };
  var MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"];
  var SOURCES = {
    "FSJP (UCAD)": "Faculté des sciences juridiques et politiques (FSJP)",
    "MESRI": "Ministère de l’Enseignement supérieur (MESRI)",
    "Mirador (MEN)": "Ministère de l’Éducation nationale (Mirador)",
    "APS": "Agence de presse sénégalaise (APS)"
  };
  /* Événements internes : gardés sur la page complète, pas sur l'accueil. */
  var BRUIT = /panel|webinaire|s[ée]minaire|colloque|c[ée]r[ée]monie|atelier|rencontre|grant writing|soft skills|\d+ ans au service|coop[ée]ration|visite/i;
  var SIGLES = /^(UCAD|FSJP|DECPC|ESOGN|UGB|UASZ|UAM|USSEIN|MESRI|ESP|EPT|BFEM|CFEE|BAC|FASTEF|CREM|ENSA|IGTDL|CBAO|EPES|UADB|UIDT|IPSL|ESMT|ENA|MEN|APS|BTS|CAP|BEP|BT|SIPEN|CSI|II|III|IV)$/;

  function el(tag, cls, texte) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (texte != null) n.textContent = texte;
    return n;
  }
  function icone(d) {
    var s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("aria-hidden", "true");
    s.setAttribute("fill", "none"); s.setAttribute("stroke", "currentColor"); s.setAttribute("stroke-width", "2");
    var p = document.createElementNS("http://www.w3.org/2000/svg", "path"); p.setAttribute("d", d); s.appendChild(p);
    return s;
  }
  var I_SOURCE = "M3 21h18M5 21V10M9.5 21V10M14.5 21V10M19 21V10M3 10l9-6 9 6z", I_DATE = "M4 6h16v15H4zM4 11h16M8 3v5M16 3v5";
  function jour(iso) { var p = iso.split("-"); return Date.UTC(+p[0], p[1] - 1, +p[2]); }
  var auj = (function () { var d = new Date(); return Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()); })();
  function dateFr(iso, annee) {
    var p = iso.split("-"), j = +p[2];
    return (j === 1 ? "1er" : j) + " " + MOIS[p[1] - 1] + (annee || +p[0] !== new Date(auj).getUTCFullYear() ? " " + p[0] : "");
  }
  /* Titres reçus tout en majuscules : au moins 4 mots de suite, sigles et codes (L1, N°11) conservés. */
  function calmer(t) {
    return t.replace(/(?:^|[\s«:])((?:[^\sa-zà-öø-ÿ]+\s+){3,}[^\sa-zà-öø-ÿ]+)/g, function (tout, bloc) {
      if ((bloc.match(/[A-ZÀ-ÖØ-Þ]{2,}/g) || []).filter(function (m) { return !SIGLES.test(m); }).length < 4) return tout;
      var mots = bloc.split(/(\s+)/).map(function (m) {
        var nu = m.replace(/^[LD][’']/, "").replace(/[^A-ZÀ-ÖØ-Þ0-9]/g, "");
        return SIGLES.test(nu) || /[A-Z]\d/.test(m) ? m : m.toLowerCase();
      }).join("");
      return tout.replace(bloc, mots.charAt(0).toUpperCase() + mots.slice(1));
    });
  }
  function cle(it) {
    var c = it.categories || [];
    if (/^Annales (Bac|du) /.test(it.source)) return "site";
    return ["site", "concours", "universites", "autres"].filter(function (k) { return c.indexOf(k) >= 0; })[0] || "education";
  }
  function limite(t) {
    var m = /jusqu[’']au\s+(\d{1,2})(?:er)?\s+([a-zéû]+)\s+(\d{4})/i.exec(t || ""), i = m ? MOIS.indexOf(m[2].toLowerCase()) : -1;
    return i < 0 ? null : m[3] + "-" + ("0" + (i + 1)).slice(-2) + "-" + ("0" + m[1]).slice(-2);
  }
  function titre(texte) {
    var t = calmer(String(texte || "")), n = el("span", "fa-titre"), i = t.indexOf(":"), s = t.slice(0, i).trim(), r = t.slice(i + 1).trim();
    if (i > 0 && s.length <= 40 && r && /[A-Za-zÀ-ÿ]/.test(s) && !/^\d\d/.test(t.slice(i + 1))) {
      n.appendChild(el("span", "fa-sujet", s + " :"));
      n.appendChild(document.createTextNode(" "));
      n.appendChild(el("span", "fa-expl", r));
    } else n.appendChild(el("span", "fa-sujet", t));
    return n;
  }
  function lien(it, k) {
    var a = el("a", "fa-item fa-" + k), ext = /^https?:/i.test(it.url);
    a.href = ext ? it.url : racine + it.url;
    if (ext) { a.target = "_blank"; a.rel = "noopener"; }
    return a;
  }
  function bas(source, date) {
    var b = el("span", "fa-bas"), n;
    if (source) { n = el("span", "fa-source"); n.appendChild(icone(I_SOURCE)); n.appendChild(el("span", "", SOURCES[source] || source)); b.appendChild(n); }
    if (date) { n = el("span", "fa-date"); n.appendChild(icone(I_DATE)); n.appendChild(el("span", "", date)); b.appendChild(n); }
    return b;
  }
  function carte(it, sansCat) {
    var k = cle(it), a = lien(it, k), c = el("span", "fa-corps");
    if (!sansCat) c.appendChild(el("span", "fa-cat", CAT[k]));
    c.appendChild(titre(it.titre));
    c.appendChild(bas(sansCat ? "" : it.source, dateFr(it.date, complet)));
    a.appendChild(c);
    return a;
  }
  function carteLimite(x) {
    var a = lien(x, cle(x)), n = Math.round((jour(x.date) - auj) / 864e5), j = el("span", "fa-jours" + (n <= 7 ? " fa-proche" : "")), c = el("span", "fa-corps");
    var rendezVous = x.nature === "rendez-vous";
    if (n) { j.appendChild(el("b", "", String(n))); j.appendChild(document.createTextNode(n > 1 ? "jours" : "jour")); }
    else j.appendChild(el("strong", "", rendezVous ? "Aujourd’hui" : "Dernier jour"));
    c.appendChild(el("span", "fa-cat", CAT[cle(x)]));
    c.appendChild(titre(x.titre));
    c.appendChild(bas(x.source, (rendezVous ? "Le " : "Jusqu’au ") + (x.date_libelle || dateFr(x.date, true))));
    a.appendChild(j); a.appendChild(c);
    return a;
  }
  function parDate(a, b) { return a.date < b.date ? 1 : a.date > b.date ? -1 : 0; }

  fetch(racine + "accueil-fil.json").then(function (r) { if (!r.ok) throw new Error("fil"); return r.json(); }).then(function (d) {
    var limites = (d.a_venir || []).slice(), pris = {};
    limites.forEach(function (x) { pris[x.url] = 1; });
    var reste = d.items.filter(function (it) {
      if (pris[it.url]) return false;
      var l = limite(it.titre);
      if (!l) return true;
      pris[it.url] = 1;
      limites.push({ titre: it.titre.replace(/[\s,(]*(?:ouvertes?\s+|candidatures\s+)?jusqu[’']au\s+\d{1,2}(?:er)?\s+\S+\s+\d{4}\)?/i, ""), date: l, categories: it.categories, source: it.source, url: it.url });
      return false;
    });
    limites = limites.filter(function (x) { return jour(x.date) >= auj; }).sort(function (a, b) { return a.date < b.date ? -1 : 1; });
    if (urgent) {
      limites.slice(0, complet ? 50 : 4).forEach(function (x) { urgent.querySelector(".fa-liste").appendChild(carteLimite(x)); });
      urgent.hidden = !limites.length;
    }
    var site = reste.filter(function (it) { return cle(it) === "site"; }).sort(parDate);
    if (nouveau) {
      site.slice(0, 3).forEach(function (it) { nouveau.querySelector(".fa-liste").appendChild(carte(it, true)); });
      nouveau.hidden = !site.length;
    }
    var nouvelles = reste.filter(function (it) { return complet || (cle(it) !== "site" && !BRUIT.test(it.titre)); }).sort(parDate);
    /* Accueil : une annonce choisie à la main garde 5 jours d’avance sur les flux automatiques. */
    if (!complet) nouvelles.sort(function (a, b) { return rang(b) - rang(a); });
    function rang(it) { return jour(it.date) + (it.choisi ? 5 * 864e5 : 0); }
    var liste = actu.querySelector(".fa-liste"), barre = actu.querySelector(".fa-filtres"), choix = "tout";
    /* Défilement vertical continu : la liste est doublée pour boucler sans saut.
       Pause : bouton, doigt posé, souris ou clavier dessus. Arrêté au départ si le téléphone demande moins d'animations. */
    var bouton = document.getElementById("fa-pause"), fenetre = actu.querySelector(".fa-fenetre"), calme = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
    var arret = !!calme;
    function defiler() {
      liste.querySelectorAll(".fa-copie").forEach(function (c) { c.remove(); });
      liste.classList.remove("fa-roule"); fenetre.classList.remove("fa-cadre");
      var h = liste.scrollHeight, assez = liste.children.length > 2 && h > 420;
      bouton.hidden = !assez;
      bouton.textContent = arret ? "▶ Faire défiler" : "❚❚ Pause";
      if (!assez || arret) return;
      Array.prototype.slice.call(liste.children).forEach(function (n) {
        var c = n.cloneNode(true); c.classList.add("fa-copie"); c.setAttribute("aria-hidden", "true"); c.tabIndex = -1; liste.appendChild(c);
      });
      fenetre.classList.add("fa-cadre"); fenetre.scrollTop = 0;
      liste.style.setProperty("--fa-duree", Math.round(h / 26) + "s");
      liste.classList.add("fa-roule");
    }
    if (bouton) {
      bouton.addEventListener("click", function () { arret = !arret; defiler(); });
      fenetre.addEventListener("touchstart", function () { fenetre.classList.add("fa-doigt"); }, { passive: true });
      ["touchend", "touchcancel"].forEach(function (e) { fenetre.addEventListener(e, function () { setTimeout(function () { fenetre.classList.remove("fa-doigt"); }, 2500); }, { passive: true }); });
    }
    function montrer() {
      liste.textContent = "";
      var l = nouvelles.filter(function (it) { return choix === "tout" || cle(it) === choix; });
      if (choix === "tout" && !complet) {
        /* Quatre par catégorie au plus : sinon une seule source occupe tout l'accueil. */
        var n = {}; l = l.filter(function (it) { var k = cle(it); n[k] = (n[k] || 0) + 1; return n[k] <= 4; });
      }
      (complet ? l : l.slice(0, 10)).forEach(function (it) { liste.appendChild(carte(it)); });
      if (!complet) defiler();
      if (!l.length) liste.appendChild(el("p", "fa-vide", "Rien de nouveau pour le moment."));
      barre.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.k === choix)); });
    }
    barre.querySelectorAll("button").forEach(function (b) { b.addEventListener("click", function () { choix = b.dataset.k; montrer(); }); });
    barre.hidden = false;
    montrer();
  }).catch(function () {
    actu.querySelector(".fa-liste").appendChild(el("p", "fa-vide", "Les actualités ne se chargent pas. Vérifiez la connexion, puis rouvrez la page."));
  });
})();
