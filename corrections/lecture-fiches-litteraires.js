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

  // Les intitulés hérités de l'OCR qui partagent un paragraphe avec une question
  // sont repérés mot pour mot ; seul leur habillage change.
  const titresNoyes = mode === 'sujet' ? (script.dataset.titresNoyes || '').split('|').filter(Boolean) : [];
  for (const intitule of titresNoyes) {
    const parcours = document.createTreeWalker(main, NodeFilter.SHOW_TEXT, {
      acceptNode(n) {
        return n.parentElement.closest('p') && !n.parentElement.closest('details,h2,h3,h4') &&
          n.data.includes(intitule) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP;
      }
    });
    const texte = parcours.nextNode();
    if (!texte) continue;
    const titreTexte = texte.splitText(texte.data.indexOf(intitule));
    titreTexte.splitText(intitule.length);
    const titre = document.createElement('span');
    titre.className = 'fiche-intertitre fiche-partie fiche-partie-isolee';
    titre.dataset.teinte = String((titresNoyes.indexOf(intitule)+1)%3);
    titre.setAttribute('role','heading');
    titre.setAttribute('aria-level','3');
    titreTexte.before(titre);
    titre.append(titreTexte);
  }

  const ar = mode === 'sujet' && script.dataset.langue === 'ar';
  const economie = mode === 'sujet' && script.dataset.parties === 'eco';
  const allemand = mode === 'sujet' && script.dataset.parties === 'de';
  const candidats = [...main.querySelectorAll('h2,h3,h4' +
    (ar ? ',[lang="ar"] p:has(> strong:first-child)' : economie ? ',p:has(> strong:first-child)' : ''))];
  const grandesPartiesAr = /^(?:أولا|اولا|ثانيا|ثالثا)\s*(?::|：|[-–—])/u;
  let index = 0;
  for (const h of candidats) {
    const texte = h.textContent.trim();
    const texteSansVoyelles = texte.replace(/[\u064B-\u065F\u0670]/gu,'');
    const partie = mode === 'corrige' ? h.tagName === 'H2' :
      /^(?:SUJET\s+(?:[IVX]+|\d+)|[IVX]+\s*[.)–—:/\-])/i.test(texte) ||
      (ar && grandesPartiesAr.test(texteSansVoyelles)) ||
      (economie && h.tagName === 'P' && /^[A-D]\.\s+\p{Lu}/u.test(texte)) ||
      (allemand && h.tagName === 'H3' && /^[1-3][.\s]+(?:COMPREHENSION|COMPETENCE|EXPRESSION)/u.test(texte));
    if (h.tagName === 'P' && !partie) continue;
    if (!partie && h.tagName === 'H2' && mode === 'sujet') continue;
    const titre = h.tagName === 'P' ? h.firstElementChild : h;
    if (h.tagName === 'P') {
      titre.setAttribute('role','heading');
      titre.setAttribute('aria-level','3');
    }
    titre.classList.add('fiche-intertitre',partie ? 'fiche-partie' : 'fiche-sous-partie');
    if (partie) titre.dataset.teinte = String(index++ % 3);
  }

  if (mode === 'corrige' && script.dataset.repere) {
    const bloc = document.createElement('aside');
    bloc.className = 'fiche-repere';
    bloc.lang = 'fr';
    bloc.dir = 'ltr';
    bloc.setAttribute('aria-label','Repère de révision');
    const titre = document.createElement('strong');
    titre.textContent = 'Repère de révision';
    const conseil = document.createElement('p');
    conseil.textContent = script.dataset.repere;
    bloc.append(titre,conseil);
    main.append(bloc);
  }
})();
