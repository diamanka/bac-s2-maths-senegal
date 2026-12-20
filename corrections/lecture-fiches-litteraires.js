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
    reference.textContent = 'Source : ' + source + (script.dataset.partiel === 'oui' ? ' · partielle' : '');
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

  // En maths L, seul un intitulé autonome reçoit le bandeau vert.
  // Les résultats à encadrer sont une liste relue pour chaque corrigé.
  if (script.dataset.maths === 'oui') {
    for (const h of main.querySelectorAll('h2,h3,h4,p > strong:only-child')) {
      const t = h.textContent.trim();
      if (!/^\[?(?:exercice|probl[eè]me)\s*(?=\w|\(|\]|$)/iu.test(t)) continue;
      h.classList.add('fiche-intertitre','fiche-exercice');
      if (h.matches('strong')) {
        h.setAttribute('role','heading');
        h.setAttribute('aria-level','3');
      }
    }
    const nettoyer = t => t.replace(/\s+/gu,' ').trim();
    const resultats = new Set((script.dataset.resultats || '').split('|').filter(Boolean));
    const fractions = new Set((script.dataset.fractions || '').split('|').filter(Boolean));
    const maths = 'http://www.w3.org/1998/Math/MathML';
    for (const n of main.querySelectorAll('p strong,li strong')) {
      const t = nettoyer(n.textContent);
      if (!resultats.has(t) || n.closest('.fiche-exercice')) continue;
      n.classList.add('fiche-resultat');
      if (!fractions.has(t) || n.childElementCount || !/^\d+\/\d+$/.test(t)) continue;
      // Fragments numériques littéraux vérifiés : pas de calcul ni de réinterprétation.
      const m = document.createElementNS(maths,'math');
      m.setAttribute('aria-label',t);
      const f = document.createElementNS(maths,'mfrac');
      for (const part of t.split('/')) {
        const val = document.createElementNS(maths,'mn');
        val.textContent = part;
        f.append(val);
      }
      m.append(f);
      n.replaceChildren(m);
    }
  }

  const ar = mode === 'sujet' && script.dataset.langue === 'ar';
  const economie = mode === 'sujet' && script.dataset.parties === 'eco';
  const allemand = mode === 'sujet' && script.dataset.parties === 'de';
  const candidats = [...main.querySelectorAll('h2,h3,h4' +
    (ar ? ',[lang="ar"] p:has(> strong:first-child)' : economie ? ',p:has(> strong:first-child)' : ''))];
  const grandesPartiesAr = /^(?:أولا|اولا|ثانيا|ثالثا)\s*(?::|：|[-–—])/u;
  let index = 0;
  for (const h of candidats) {
    if (h.classList.contains('fiche-exercice')) continue;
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

  // Les réponses restent intactes : seul le rôle des paragraphes est signalé.
  if (mode === 'corrige' && script.dataset.ensayo === 'oui') {
    for (const tema of main.querySelectorAll('h3')) {
      if (!/^Tema\s+[12]\s*[—–-]/iu.test(tema.textContent.trim())) continue;
      tema.dataset.ficheRole = 'question';
      const paragraphs = [];
      for (let p = tema.nextElementSibling; p && !p.matches('h1,h2,h3'); p = p.nextElementSibling) {
        const bloc = p.matches('.sample[lang="es"]') ? [...p.querySelectorAll(':scope > p')] : [p];
        for (const n of bloc) {
          if (n.matches('p') && !n.querySelector('small') && n.textContent.trim()) paragraphs.push(n);
        }
      }
      if (paragraphs.length < 2) continue;
      paragraphs.forEach((p,i) => {
        if (/^(?:En conclusi[oó]n|Para concluir|Por eso)\b/iu.test(p.textContent.trim()) && i === paragraphs.length-1)
          p.dataset.ficheRole = 'conclusion';
        else p.dataset.ficheRole = i === 0 ? 'entree' : 'argument';
      });
    }
  }

  // Hiérarchiser les seules expressions que le corrigé signale déjà en gras.
  // Pas d'inférence sur le rôle ni de modification des expressions d'origine.
  if (mode === 'corrige' && script.dataset.rythme === 'oui') {
    for (const mot of main.querySelectorAll('p > strong, li > strong, p > b, li > b')) {
      const t = mot.textContent.trim();
      const p = mot.parentElement;
      if (!t || t.length > 58 || t.length === p.textContent.trim().length) continue;
      if (mot.closest('aside, details, table, a, .doc-entete-bac, .fiche-intertitre, [class*="meta"]')) continue;
      mot.classList.add('fiche-mot-utile');
      if (/:$/.test(t) && p.firstElementChild === mot && !p.textContent.slice(0, p.textContent.indexOf(t)).trim())
        p.classList.add('fiche-transition');
    }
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
