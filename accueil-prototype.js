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

  function currentNiveau() {
    if (!data) return null;
    return data.niveaux.find(function (n) { return n.id === niveau.value; }) || null;
  }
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

  function updateGo() {
    var m = currentMatiere();
    var s = currentSerie();
    if (m) {
      go.href = hrefFor(m.u);
      go.setAttribute("aria-disabled", "false");
      status.textContent = "Ouvre les sujets de " + m.label + ".";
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

  function onNiveau() {
    var n = currentNiveau();
    serie.disabled = !n;
    matiere.disabled = true;
    fillSelect(serie, n ? n.series : [], "Série");
    fillSelect(matiere, [], "Matière");
    if (n && n.series.length === 1) {
      serie.value = n.series[0].id;
      onSerie();
      return;
    }
    updateGo();
  }
  function onSerie() {
    var s = currentSerie();
    matiere.disabled = !s;
    var mats = s ? s.matieres.map(function (m) { return { id: m.u, label: m.label }; }) : [];
    fillSelect(matiere, mats, "Matière");
    updateGo();
  }

  function fillRandomSeries() {
    if (!randomSerie || !data) return;
    randomSerie.innerHTML = "";
    var term = data.niveaux.find(function (n) { return n.id === "terminale"; });
    (term ? term.series : []).forEach(function (s) {
      if (data.sujets[s.id] && data.sujets[s.id].length) {
        randomSerie.appendChild(el("option", { value: s.id }, s.label));
      }
    });
    var chosen = currentSerie();
    if (chosen && data.sujets[chosen.id]) randomSerie.value = chosen.id;
  }

  niveau.addEventListener("change", onNiveau);
  serie.addEventListener("change", function () { onSerie(); fillRandomSeries(); });
  matiere.addEventListener("change", updateGo);
  go.addEventListener("click", function (e) {
    if (go.getAttribute("aria-disabled") === "true") e.preventDefault();
  });

  randomBtn.addEventListener("click", function () {
    if (!data) {
      randomOut.textContent = "La liste des sujets n’a pas pu être chargée.";
      return;
    }
    var id = randomSerie.value;
    var list = data.sujets[id] || [];
    if (!list.length) {
      randomOut.textContent = "Aucun sujet tiré pour cette série.";
      return;
    }
    var pick = list[Math.floor(Math.random() * list.length)];
    randomOut.innerHTML = "";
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
    fillRandomSeries();
    updateGo();
  }).catch(function () {
    status.textContent = "Le choix guidé est indisponible. Utilisez les cartes ou la recherche.";
    randomOut.textContent = "Le tirage de sujet est indisponible. Les cartes ci-dessous restent accessibles.";
  });

  /* Fil d'actualité */
  var feedRoot = document.getElementById("ap-feed");
  var filtersBox = document.getElementById("ap-filters");
  var pauseBtn = document.getElementById("ap-pause");
  var viewport = document.getElementById("ap-viewport");
  var track = document.getElementById("ap-track");
  var pinBox = document.getElementById("ap-pin");
  var avenir = document.getElementById("ap-avenir");
  var avenirList = document.getElementById("ap-avenir-list");
  var filter = "all";
  var paused = false;
  var feed = null;
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var phone = window.matchMedia && matchMedia("(max-width: 860px)").matches;

  function itemNode(item, clone) {
    var a = el("a", { class: "ap-item", href: hrefFor(item.url) });
    if (/^https?:/i.test(item.url)) { a.target = "_blank"; a.rel = "noopener"; }
    if (clone) a.setAttribute("tabindex", "-1");
    a.appendChild(el("b", null, item.titre));
    a.appendChild(el("span", { class: "ap-meta" }, (item.date_libelle || item.date) + " · " + item.source));
    return a;
  }

  function visibleItems() {
    if (!feed) return [];
    return feed.items.filter(function (it) {
      if (it.id === feed.epinglé) return false;
      if (filter === "all") return true;
      return (it.categories || []).indexOf(filter) !== -1;
    });
  }

  function renderFeed() {
    if (!feed) return;
    var pinned = feed.items.find(function (it) { return it.id === feed.epinglé; });
    pinBox.innerHTML = "";
    if (pinned && (filter === "all" || (pinned.categories || []).indexOf(filter) !== -1)) {
      pinBox.hidden = false;
      pinBox.appendChild(el("div", { class: "ap-kicker" }, "À la une"));
      var a = el("a", { href: hrefFor(pinned.url) }, pinned.titre);
      if (/^https?:/i.test(pinned.url)) { a.target = "_blank"; a.rel = "noopener"; }
      pinBox.appendChild(a);
      pinBox.appendChild(el("span", { class: "ap-meta" }, (pinned.date_libelle || pinned.date) + " · " + pinned.source));
    } else {
      pinBox.hidden = true;
    }
    var items = visibleItems();
    track.innerHTML = "";
    if (!items.length) {
      track.appendChild(el("p", { class: "ap-empty" }, "Aucun autre élément dans ce filtre."));
      viewport.classList.add("is-static");
      viewport.classList.remove("is-playing");
      return;
    }
    items.forEach(function (it) { track.appendChild(itemNode(it, false)); });
    var play = !reduce && !phone && !paused && items.length > 2;
    if (play) {
      items.forEach(function (it) {
        var c = itemNode(it, true);
        c.classList.add("ap-clone");
        c.setAttribute("aria-hidden", "true");
        track.appendChild(c);
      });
      viewport.classList.add("is-playing");
      viewport.classList.remove("is-static");
      viewport.style.setProperty("--ap-duration", Math.max(24, items.length * 6) + "s");
    } else {
      viewport.classList.remove("is-playing");
      viewport.classList.add("is-static");
    }
  }

  function setPaused(next) {
    paused = next;
    pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
    pauseBtn.textContent = paused ? "Reprendre" : "Pause";
    renderFeed();
  }

  pauseBtn.addEventListener("click", function () { setPaused(!paused); });

  function buildFilters() {
    filtersBox.innerHTML = "";
    var all = el("button", { type: "button", "aria-pressed": "true" }, "Tout");
    all.addEventListener("click", function () { filter = "all"; syncFilters(); renderFeed(); });
    filtersBox.appendChild(all);
    (feed.filtres || []).forEach(function (f) {
      var has = feed.items.some(function (it) { return (it.categories || []).indexOf(f.id) !== -1; });
      if (!has) return;
      var b = el("button", { type: "button", "aria-pressed": "false", "data-filter": f.id }, f.label);
      b.addEventListener("click", function () { filter = f.id; syncFilters(); renderFeed(); });
      filtersBox.appendChild(b);
    });
  }
  function syncFilters() {
    filtersBox.querySelectorAll("button").forEach(function (b) {
      var id = b.getAttribute("data-filter") || "all";
      b.setAttribute("aria-pressed", id === filter ? "true" : "false");
    });
  }

  function renderAvenir() {
    var list = (feed && feed.a_venir) || [];
    var today = new Date();
    today.setHours(0, 0, 0, 0);
    list = list.filter(function (x) { return new Date(x.date + "T00:00:00") >= today; });
    if (!list.length) { avenir.hidden = true; return; }
    avenir.hidden = false;
    avenirList.innerHTML = "";
    list.forEach(function (x) {
      var li = el("li");
      var a = el("a", { href: hrefFor(x.url) }, x.titre);
      if (/^https?:/i.test(x.url)) { a.target = "_blank"; a.rel = "noopener"; }
      li.appendChild(a);
      li.appendChild(el("span", { class: "ap-meta" }, (x.public ? x.public + " · " : "") + x.date_libelle + " · " + x.source));
      avenirList.appendChild(li);
    });
  }

  function syncPauseVisibility() {
    pauseBtn.hidden = !!(reduce || phone);
  }
  syncPauseVisibility();
  if (window.matchMedia) {
    var phoneMq = matchMedia("(max-width: 860px)");
    var onPhone = function () { phone = phoneMq.matches; syncPauseVisibility(); renderFeed(); };
    if (phoneMq.addEventListener) phoneMq.addEventListener("change", onPhone);
    else if (phoneMq.addListener) phoneMq.addListener(onPhone);
  }

  fetch("accueil-fil.json").then(function (r) {
    if (!r.ok) throw new Error("fil");
    return r.json();
  }).then(function (d) {
    feed = d;
    buildFilters();
    renderFeed();
    renderAvenir();
  }).catch(function () {
    feedRoot.setAttribute("data-fallback", "1");
    wireFallbackFilters();
  });

  function wireFallbackFilters() {
    if (!filtersBox) return;
    filtersBox.querySelectorAll("button").forEach(function (b) {
      b.addEventListener("click", function () {
        var id = b.getAttribute("data-filter") || "all";
        filtersBox.querySelectorAll("button").forEach(function (other) {
          other.setAttribute("aria-pressed", other === b ? "true" : "false");
        });
        var pin = pinBox;
        if (pin) pin.hidden = !(id === "all" || id === "bac");
        track.querySelectorAll(".ap-item").forEach(function (item) {
          var text = (item.textContent || "").toLowerCase();
          var show = id === "all"
            || (id === "bac" && text.indexOf("bac") !== -1)
            || (id === "concours" && text.indexOf("esp") !== -1)
            || (id === "education" && text.indexOf("thies") !== -1 || id === "education" && text.indexOf("thiès") !== -1)
            || (id === "site" && text.indexOf("annales bac") !== -1);
          item.hidden = !show;
        });
      });
    });
  }

  function renderAvenirFallback() {
    /* Le bloc statique déjà présent dans la page reste visible. */
  }
})();
