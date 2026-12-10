(() => {
  function filter(root, group) {
    for (const tab of root.querySelectorAll('.ann-tabs button')) tab.setAttribute('aria-pressed', String(tab.dataset.g === group));
    for (const card of root.querySelectorAll('.ann-card[data-g]')) {
      card.hidden = group !== 'all' && card.dataset.g !== group && !(group === 'r' && ['3','4'].includes(card.dataset.g));
      if (card.hidden) card.open = false;
    }
    for (const section of root.querySelectorAll('.ann-section')) section.hidden = !section.querySelector('.ann-card:not([hidden])');
  }
  document.addEventListener('click', (event) => {
    const tab = event.target.closest('.ann-catalogue .ann-tabs button');
    if (tab) filter(tab.closest('.ann-catalogue'), tab.dataset.g);
    const button = event.target.closest('.ann-preview-toggle');
    if (!button) return;
    const wrap = button.closest('.ann-pdf');
    const frame = wrap.querySelector('iframe');
    if (frame) frame.remove();
    else {
      const link = wrap.querySelector('a');
      const preview = document.createElement('iframe');
      preview.className = 'ann-preview';
      preview.title = link.textContent.trim();
      preview.src = link.href;
      wrap.append(preview);
    }
    button.textContent = frame ? 'Aperçu dans la page' : 'Fermer l’aperçu';
    button.setAttribute('aria-expanded', String(!frame));
  });
})();
