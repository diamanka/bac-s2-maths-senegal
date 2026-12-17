/* Préparer uniquement les transcriptions identifiées dans les annales L2. */
(() => {
  if (!document.querySelector('meta[name="annales-sujet-transcrit"]')) return;
  const main = document.querySelector('main');
  const card = main?.querySelector(':scope > .card');
  const original = card?.querySelector(':scope > .entete');
  const banner = card?.querySelector(':scope > .bandeau');
  const sourceMeta = original?.querySelector('.d');
  if (!main || !card || !banner || !sourceMeta) return;

  const make = (parent, tag, klass, text) => {
    const node = document.createElement(tag);
    if (klass) node.className = klass;
    if (text) node.textContent = text;
    parent.append(node);
    return node;
  };
  const page = document.createDocumentFragment();
  const header = make(page, 'div', 'doc-entete-bac doc-entete-transcription');
  header.dir = 'ltr';
  header.lang = 'fr';
  header.setAttribute('role', 'group');
  header.setAttribute('aria-label', 'Références du sujet transcrit');
  const row = make(header, 'div', 'doc-bac-ligne');
  const left = make(row, 'div', 'doc-bac-source');
  const logo = make(left, 'img', 'doc-logo-annales');
  logo.src = new URL('../logo.png', document.currentScript.src).href;
  logo.width = 52;
  logo.height = 52;
  logo.alt = '';
  make(left, 'strong', '', 'Annales du Bac Sénégal');
  make(left, 'div', 'doc-bac-label', 'Transcription pédagogique');
  const right = make(row, 'div', 'doc-bac-meta');
  const printed = document.querySelector('meta[name="annales-series-sujet-transcrit"]')?.content;
  const elements = [...sourceMeta.childNodes];
  const end = elements.findIndex(n => n.nodeName === 'BR');
  if (printed && end >= 0) {
    make(right, 'strong', 'doc-bac-series', printed.split('|').join(' · '));
    for (const child of elements.slice(end + 1)) right.append(child.cloneNode(true));
  } else {
    for (const child of elements) right.append(child.cloneNode(true));
  }
  const verified = document.querySelector('meta[name="annales-code-sujet-transcrit"]')?.content;
  if (verified) {
    for (const n of right.childNodes) {
      if (n.nodeType === 3 && /^\s*Code\s*:/.test(n.textContent)) {
        n.textContent = 'Code : ' + verified;
      }
    }
  }
  const title = make(header, 'div', 'doc-bac-titre');
  make(title, 'strong', '', banner.querySelector('strong')?.textContent?.trim() || 'Sujet du Bac');
  const status = /partiell/i.test(banner.querySelector('.badge')?.textContent || '');
  make(title, 'span', 'doc-bac-non-officiel', status ? 'Transcription partielle non officielle' : 'Transcription non officielle');
  for (const link of banner.querySelectorAll('a[href]')) title.append(link.cloneNode(true));
  const source = [...banner.childNodes].map(n => n.textContent || '').join(' ')
    .match(/Source\s*:\s*(Office du Bac|web)/i);
  if (source) make(title, 'span', 'doc-bac-source-note',
    'Source : ' + (/office/i.test(source[1]) ? 'Office du Bac' : 'web'));

  for (const child of [...card.childNodes]) {
    if (child === original || child === banner) continue;
    // Un bloc multilingue est une section, afin de reporter son exercice sur
    // plusieurs feuilles tout en conservant la langue et le sens des lettres.
    if (child.nodeType === 1 && child.matches('div[lang],div[dir]') && child.children.length > 1) {
      const section = document.createElement('section');
      for (const attr of child.attributes) section.setAttribute(attr.name, attr.value);
      section.append(...child.childNodes);
      page.append(section);
    } else page.append(child);
  }
  main.replaceChildren(page);
  document.body.classList.add('doc-transcription');
})();
