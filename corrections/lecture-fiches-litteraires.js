/* Opt-in au niveau du document ; les énoncés du dépôt restent inchangés. */
(() => {
  const script = document.currentScript;
  const mode = script?.dataset.fiche;
  const main = document.querySelector('main');
  if (!main || !['sujet', 'corrige'].includes(mode)) return;
  document.body.classList.add('fiche-litteraire');
  // Attendre que le lecteur ait mesuré ses feuilles à la largeur A4.
  const suivi = new MutationObserver(() => {
    if (!main.querySelector('.doc-feuille-corps > *')) return;
    document.body.classList.add('fiche-mobile-fluide');
    suivi.disconnect();
  });
  suivi.observe(main,{childList:true,subtree:true});

  if (mode === 'sujet') {
    const card = main.querySelector(':scope > .card');
    const original = card?.querySelector(':scope > .warn');
    const source = script.dataset.source;
    if (!card || !original || !source) return;
    document.body.classList.add('fiche-est-sujet');
    const courte = document.createElement('p');
    courte.className = 'fiche-source-courte';
    const statut = document.createElement('strong');
    statut.textContent = 'Transcription non officielle';
    const reference = document.createElement('span');
    reference.textContent = script.dataset.partiel === 'oui' ? 'Source : web · partielle' : 'Source : ' + source;
    courte.append(statut,reference);
    original.before(courte);
    const details = document.createElement('details');
    details.className = 'fiche-provenance';
    const titre = document.createElement('summary');
    titre.textContent = 'Détails de la transcription';
    details.append(titre);
    original.classList.remove('warn');
    details.append(original);
    card.append(details);
  }

  const candidats = [...main.querySelectorAll('h2,h3,h4')];
  let index = 0;
  for (const h of candidats) {
    const texte = h.textContent.trim();
    const partie = mode === 'corrige' ? h.tagName === 'H2' :
      /^(?:SUJET\s+(?:[IVX]+|\d+)|[IVX]+\s*[.)–—:])/i.test(texte);
    if (!partie && h.tagName === 'H2' && mode === 'sujet') continue;
    h.classList.add('fiche-intertitre',partie ? 'fiche-partie' : 'fiche-sous-partie');
    if (partie) h.dataset.teinte = String(index++ % 3);
  }

  if (mode === 'corrige' && script.dataset.repere) {
    const bloc = document.createElement('aside');
    bloc.className = 'fiche-repere';
    bloc.setAttribute('aria-label','Repère de révision');
    const titre = document.createElement('strong');
    titre.textContent = 'Repère de révision';
    const conseil = document.createElement('p');
    conseil.textContent = script.dataset.repere;
    bloc.append(titre,conseil);
    main.append(bloc);
  }
})();
