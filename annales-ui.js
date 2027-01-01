/* Bouton accueil généralisé (Ousmane 21/12) : retour rapide à l'accueil partout,
   autres boutons du haut inchangés. */
(() => {
  if (document.querySelector('a.home-pill')) return;
  const racine = new URL('./', document.currentScript.src);
  if (location.pathname === racine.pathname || location.pathname === racine.pathname + 'index.html') return;
  const st = document.createElement('style');
  st.textContent = '.nav-pills{position:fixed;right:14px;bottom:14px;z-index:60;display:flex;flex-direction:column;gap:8px;align-items:flex-end}.home-pill{display:inline-flex;align-items:center;gap:6px;background:#1b5fc4;color:#fff;text-decoration:none;font:600 .85rem system-ui,sans-serif;padding:9px 14px;border-radius:99px;box-shadow:0 4px 12px rgba(0,0,0,.18)}';
  document.head.appendChild(st);
  const span = document.createElement('span'); span.className = 'nav-pills';
  const a = document.createElement('a'); a.className = 'home-pill'; a.href = racine.href;
  a.setAttribute('aria-label', 'Retour à l’accueil'); a.textContent = '← Accueil';
  span.append(a); document.body.append(span);
})();
(() => {
  const racine = new URL('./', document.currentScript.src);
  const vendor = new URL('lecteur-pdf/', racine);
  const indexPDF = new URL('corrections/entetes-pdf-rediges.json?v=319', racine);
  let cartouchesPDF;
  async function entetePDF(lien) {
    const u = new URL(lien.href);
    const dossier = new URL('corrections/pdf/', racine);
    if (u.origin !== dossier.origin || !u.pathname.startsWith(dossier.pathname) || !/\.pdf$/i.test(u.pathname)) return null;
    const index = await (cartouchesPDF ??= fetch(indexPDF).then(r => r.ok ? r.json() : null)
      .catch(() => null));
    const cle = decodeURIComponent(u.pathname.slice(racine.pathname.length));
    const a = decodeURIComponent(u.hash.slice(1));
    return index?.[cle]?.[a] || null;
  }
  function cartouchePDF(d) {
    const box = document.createElement('div');
    box.className = 'ann-pdf-entete';
    box.setAttribute('role','group');box.setAttribute('aria-label','Références de l’épreuve');
    box.lang='fr';box.dir='ltr';
    const ajouter = (p, t, c, v) => {
      const n = document.createElement(t); if(c)n.className=c; if(v)n.textContent=v;
      p.append(n);return n;
    };
    const ligne=ajouter(box,'div','ann-pdf-entete-ligne');
    const source=ajouter(ligne,'div','ann-pdf-entete-source');
    ajouter(source,'div','ann-pdf-entete-label','Sujet de référence');
    ajouter(source,'strong','','Office du Baccalauréat');
    ajouter(source,'div','','Baccalauréat du Sénégal');
    const ref=ajouter(ligne,'div','ann-pdf-entete-ref');
    ajouter(ref,'div','ann-pdf-entete-label',d.series.length===1?'Série':'Séries');
    ajouter(ref,'strong','ann-pdf-entete-series',d.series.join(' · '));
    if(d.annee||d.groupe)ajouter(ref,'div','',[d.annee,d.groupe].filter(Boolean).join(' · '));
    if(d.code)ajouter(ref,'div','','Code : '+d.code);
    const titre=ajouter(box,'div','ann-pdf-entete-titre');
    if(d.matiere)ajouter(titre,'strong','',d.matiere);
    ajouter(titre,'span','ann-pdf-entete-badge','Corrigé non officiel');
    if(d.sujet){
      const a=ajouter(titre,'a','','Voir le sujet original');
      a.href=new URL(d.sujet,racine).href;a.target='_blank';a.rel='noopener';
    }
    return box;
  }
  let engine;
  const loadPDF = () => engine ??= import(new URL('pdf.min.mjs', vendor)).then(pdf => {
    pdf.GlobalWorkerOptions.workerSrc = new URL('pdf.worker.min.mjs', vendor).href;
    return pdf;
  });
  const states = new WeakMap();
  const active = new Set();
  const visible = node => node.isConnected && !node.closest('[hidden], details:not([open])') && !!node.getClientRects().length;

  function filter(root, group) {
    for (const tab of root.querySelectorAll('.ann-tabs button')) tab.setAttribute('aria-pressed', String(tab.dataset.g === group));
    for (const card of root.querySelectorAll('.ann-card[data-g]')) {
      card.hidden = group !== 'all' && card.dataset.g !== group && !(group === 'r' && ['3','4'].includes(card.dataset.g));
      if (card.hidden) card.open = false;
    }
    for (const section of root.querySelectorAll('.ann-section')) section.hidden = !section.querySelector('.ann-card:not([hidden])');
    // Un filtre sans épreuve doit rester explicite, notamment sur téléphone.
    let empty = root.querySelector('.ann-filter-empty');
    const tabs = root.querySelector('.ann-tabs');
    if (!empty && tabs) {
      empty = document.createElement('p');
      empty.className = 'ann-hint ann-filter-empty';
      empty.setAttribute('role','status');
      empty.hidden = true;
      tabs.after(empty);
    }
    if (empty) {
      const hasCards = !!root.querySelector('.ann-card:not([hidden])');
      empty.hidden = hasCards;
      empty.textContent = hasCards ? '' : group === 'all'
        ? 'Aucune épreuve répertoriée pour le moment.'
        : 'Aucune épreuve répertoriée dans ce groupe. Choisissez « Tous les groupes » pour voir les autres épreuves.';
    }
  }

  function clear(reader) {
    const state = states.get(reader);
    if (!state) return;
    states.delete(reader);
    active.delete(reader);
    state.observer?.disconnect();
    state.frameObserver?.disconnect();
    state.task?.destroy().catch(() => {});
    reader.querySelector('.ann-render')?.replaceChildren();
    reader.querySelector('.ann-mention')?.remove();
    delete reader.dataset.open;
  }

  function zoneRendu(reader) {
    return reader.querySelector('.ann-render') ?? reader.appendChild(Object.assign(document.createElement('div'), {className:'ann-render'}));
  }

  // Mention discrète sous les sujets (accord d’Ousmane, 31/12/2026). Hors du document : PDF et scans restent intacts.
  function mentionSujet(reader) {
    if (reader.closest('.ann-correction') || !/^Sujet/.test(reader.querySelector('a').textContent.trim()) || reader.querySelector('.ann-mention')) return;
    const p = document.createElement('p');
    p.className = 'ann-mention'; p.lang = 'fr'; p.dir = 'ltr';
    p.textContent = 'Annales du Sénégal · annalesdusenegal.com';
    p.style.cssText = 'margin:.35rem 0 .6rem;text-align:center;font:500 12px/1.4 system-ui,sans-serif;color:inherit;opacity:.8';
    reader.append(p);
  }

  async function render(reader) {
    if (states.has(reader) || !visible(reader)) return;
    const link = reader.querySelector('a');
    const view = zoneRendu(reader);
    const title = link.textContent;
    const state = {};
    active.add(reader);
    states.set(reader, state);
    reader.dataset.open = 'true';
    mentionSujet(reader);
    const live = () => states.get(reader) === state;
    const fail = () => {
      if (!live()) return;
      clear(reader);
      view.textContent = 'Le document ne s’affiche pas ici.';
      reader.dataset.failed = 'true';
    };
    if (reader.dataset.kind === 'images') {
      for (const [i, src] of JSON.parse(reader.dataset.images).entries()) {
        const img = new Image();
        img.alt = `${title} — page ${i + 1}`;
        img.loading = i ? 'lazy' : 'eager';
        img.onerror = fail;
        img.src = src;
        view.append(img);
      }
      return;
    }
    if (reader.dataset.kind === 'html') {
      let ext = false;
      try { ext = new URL(link.href, location.href).origin !== location.origin; } catch {}
      if (ext) {
        const box = document.createElement('div');
        box.style.cssText = 'padding:1.5rem 1rem;text-align:center;line-height:1.6';
        const p = document.createElement('p');
        p.textContent = 'Ce corrigé est hébergé sur un autre site, qui n’autorise pas son affichage ici.';
        const a = document.createElement('a');
        a.href = link.href; a.target = '_blank'; a.rel = 'noopener noreferrer';
        a.textContent = 'Ouvrir le corrigé sur le site d’origine';
        a.style.cssText = 'display:inline-block;padding:.7rem 1.2rem;background:#00853f;color:#fff;border-radius:8px;text-decoration:none;font-weight:600';
        box.append(p, a); view.append(box);
        return;
      }
      const frame = document.createElement('iframe');
      frame.title = title;
      const written = /^Corrigé rédigé/i.test(title.trim()) && /\.html$/i.test(new URL(link.href).pathname);
      if (written) {
        const url = new URL(link.href);
        url.searchParams.set('lecture','document');
        frame.classList.add('ann-frame-document');
        frame.src = url.href;
      } else frame.src = link.href;
      frame.addEventListener('load', () => {
        try {
          const doc = frame.contentDocument; if (!doc) return;
          // Les anciennes transcriptions CFEE peuvent avoir un titre trop long pour le lecteur mobile imbriqué.
          // La feuille demeure intacte : la protection est uniquement visuelle, sur les HTML de même origine.
          if (/\/concours\/cfee\/(?:sujets|corriges)\/[^/]+\.html$/i.test(new URL(frame.src).pathname)) {
            const style = doc.createElement('style');
            style.textContent = '@media(max-width:300px){html,body,h1,h2,h3,.box,.box li{overflow-wrap:anywhere;hyphens:auto}h1{font-size:clamp(1.35rem,6vw,2rem)}}';
            doc.head.append(style);
          }
          if(doc.querySelector('meta[name=annales-sujet-transcrit]'))frame.classList.add('ann-frame-document');
          const main = doc.querySelector('main');
          const fit = () => {
            // hauteur de la feuille affichée (la page découpée en feuilles), sans le vide restant
            const h = main ? Math.ceil(main.getBoundingClientRect().bottom + 24) : Math.max(doc.documentElement.scrollHeight, doc.body.scrollHeight);
            if (live() && frame.style.height !== h + 'px') frame.style.height = h + 'px';
          };
          fit();
          if (window.ResizeObserver) {
            state.frameObserver?.disconnect();
            state.frameObserver = new ResizeObserver(fit);
            state.frameObserver.observe(doc.body); if (main) state.frameObserver.observe(main);
          }
          doc.addEventListener('click', () => setTimeout(fit, 0), true);
          doc.fonts?.ready.then(fit);
        } catch {}
      });
      view.append(frame);
      return;
    }
    view.textContent = 'Chargement…';
    // L’en-tête du lecteur est indépendant du fichier original et du chargement PDF.js.
    entetePDF(link).then(d => {
      if(d && live() && !reader.querySelector('.ann-pdf-entete')) view.before(cartouchePDF(d));
    }).catch(() => {});
    try {
      const pdf = await loadPDF();
      if (!live()) return;
      const dir = name => new URL(name + '/', vendor).href;
      state.task = pdf.getDocument({url:link.href, cMapUrl:dir('cmaps'), cMapPacked:true,
        standardFontDataUrl:dir('standard_fonts'), wasmUrl:dir('wasm'), isEvalSupported:false});
      const file = await state.task.promise;
      if (!live()) return;
      const anchor = new URL(link.href).hash;
      const page = /^#page=(\d+)$/.exec(anchor);
      const n = page ? Number(page[1]) : 1;
      const start = Number.isSafeInteger(n) && n >= 1 && n <= file.numPages ? n : 1;
      const paint = async (slot, n) => {
        const sheet = await file.getPage(n);
        if (!live()) return;
        const unit = sheet.getViewport({scale:1});
        const width = Math.min(1500, Math.max(760, (view.clientWidth || 380) * Math.min(2, devicePixelRatio || 1)));
        const viewport = sheet.getViewport({scale:width / unit.width});
        const canvas = document.createElement('canvas');
        canvas.width = Math.ceil(viewport.width);
        canvas.height = Math.ceil(viewport.height);
        canvas.setAttribute('role','img');
        canvas.setAttribute('aria-label',`${title} — page ${n}`);
        await sheet.render({canvas, canvasContext:canvas.getContext('2d'), viewport}).promise;
        if (live()) slot.replaceChildren(canvas);
      };
      const first = document.createElement('div');
      await paint(first, start);
      if (!live()) return;
      view.replaceChildren(first);
      state.observer = new IntersectionObserver(entries => {
        for (const entry of entries) if (entry.isIntersecting) {
          state.observer.unobserve(entry.target);
          paint(entry.target, Number(entry.target.dataset.page)).catch(fail);
        }
      }, {rootMargin:'400px'});
      for (let n=start+1;n<=file.numPages;n++) {
        const slot = document.createElement('div');
        slot.className = 'ann-sheet';
        slot.dataset.page = n;
        view.append(slot);
        state.observer.observe(slot);
      }
    } catch { fail(); }
  }

  function openIn(root) {
    for (const reader of active) if (!visible(reader)) clear(reader);
    for (const reader of root.querySelectorAll('.ann-reader[data-auto]:not([data-failed])')) {
      if (visible(reader)) render(reader);
    }
  }
  window.Annales = {openIn};
  document.addEventListener('toggle', event => {
    const box = event.target;
    if (!box.matches?.('.ann-card,.ann-correction')) return;
    if (box.open && box.matches('.ann-card')) {
      for (const other of box.parentElement.querySelectorAll('.ann-card[open]')) if (other !== box) other.open = false;
      const docs = box.querySelector(':scope > .ann-docs');
      if (docs && !docs.querySelector('.ann-close')) {
        const bouton = document.createElement('button');
        bouton.type = 'button'; bouton.className = 'ann-close'; bouton.textContent = '← Retour aux épreuves';
        docs.append(bouton);
      }
    }
    if (!box.open) {
      for (const reader of box.querySelectorAll('.ann-reader')) clear(reader);
      for (const inner of box.querySelectorAll('details[open]')) inner.open = false;
    } else openIn(box);
  }, true);
  document.addEventListener('click', event => {
    const close = event.target.closest('.ann-close');
    if (close) {
      const card = close.closest('.ann-card');
      const summary = card.querySelector(':scope > summary');
      card.open = false;
      summary.focus({preventScroll:true});
      summary.scrollIntoView({block:'nearest'});
      return;
    }
    const tab = event.target.closest('.ann-catalogue .ann-tabs button');
    if (tab) filter(tab.closest('.ann-catalogue'), tab.dataset.g);
    const link = event.target.closest('.ann-reader > a');
    if (!link || link.parentElement.dataset.failed || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    render(link.parentElement);
  });
  new MutationObserver(() => {
    for (const reader of active) if (!reader.isConnected) clear(reader);
  }).observe(document.body,{childList:true,subtree:true});
})();

/* Onglets BFEM/CFEE sans statistiques : compléter le contrat clavier/ARIA du
   contrôleur natif. Le module Statistiques gère déjà ses quatre onglets. */
(() => {
  const niveau = ['bfem','cfee'].find(n => location.pathname.startsWith(
    new URL('./college/'+n+'/', document.currentScript.src).pathname));
  if (!niveau || document.getElementById('st-source')) return;
  const bars = document.querySelectorAll('main .tabs[role="tablist"]');
  if (bars.length !== 1) return;
  const bar = bars[0];
  const boutons = Array.from(bar.children);
  const cles = ['annales', 'fiches', 'exercices'];
  if (boutons.length !== cles.length || boutons.some((b,i) =>
    !b.matches('button.tab[role="tab"]') || b.dataset.t !== cles[i])) return;
  const panels = Array.from(bar.parentElement.children).filter(p => p.matches('section.panel[data-p]'));
  if (panels.length !== cles.length || panels.some((p,i) => p.dataset.p !== cles[i])) return;
  const active = boutons.filter(b => b.getAttribute('aria-selected') === 'true');
  if (active.length !== 1 || panels.some((p,i) => p.hidden === (boutons[i] === active[0]))) return;
  const ids = cles.flatMap((k,i) => [boutons[i].id || niveau+'-tab-'+k, panels[i].id || niveau+'-panel-'+k]);
  const nodes = boutons.flatMap((b,i) => [b,panels[i]]);
  if (new Set(ids).size !== ids.length || ids.some((id,i) => {
    const n = document.getElementById(id); return n && n !== nodes[i];
  })) return;
  if (!bar.hasAttribute('aria-label') && !bar.hasAttribute('aria-labelledby'))
    bar.setAttribute('aria-label','Ressources de la matière');
  boutons.forEach((b,i) => {
    const panel = panels[i];
    b.id = ids[2*i]; panel.id = ids[2*i+1];
    b.setAttribute('aria-controls',panel.id);
    panel.setAttribute('role','tabpanel');
    panel.setAttribute('aria-labelledby',b.id);
    panel.tabIndex = 0;
  });
  const sync = () => boutons.forEach(b => {
    b.tabIndex = b.getAttribute('aria-selected') === 'true' ? 0 : -1;
  });
  sync();
  // Le clic natif reste responsable de l'affichage et du fragment d'URL.
  bar.addEventListener('click', e => {
    if (boutons.includes(e.target.closest('[role="tab"]'))) sync();
  });
  bar.addEventListener('keydown', e => {
    const i = boutons.indexOf(e.target.closest('[role="tab"]'));
    if (i < 0 || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    let j;
    if (e.key === 'ArrowRight') j = (i+1)%boutons.length;
    else if (e.key === 'ArrowLeft') j = (i+boutons.length-1)%boutons.length;
    else if (e.key === 'Home') j = 0;
    else if (e.key === 'End') j = boutons.length-1;
    else return;
    e.preventDefault();
    boutons[j].click(); boutons[j].focus();
  });
})();
