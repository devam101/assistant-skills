/* D HTML Creator — optional dependency-free slide deck controls.
 * Add `data-visual-deck` to a container and `data-slide` to each slide.
 * Optional buttons: data-next, data-prev, data-present, data-fullscreen,
 * data-notes-toggle, data-goto-slide="0"; data-presentation-progress.
 * Optional notes: data-presenter-notes (initially hidden).
 * Keyboard: arrows/PageUp/PageDown/Space, Home/End, P, F, N.
 * No default appearance or source content is imposed.
 */
(() => {
  'use strict';
  const init = () => {
    const deck = document.querySelector('[data-visual-deck]');
    if (!deck || deck.dataset.deckInitialized) return;
    deck.dataset.deckInitialized = 'true';
    const slides = [...deck.querySelectorAll('[data-slide]')];
    if (!slides.length) return;
    const progress = [...document.querySelectorAll('[data-presentation-progress]')];
    const prevButtons = [...document.querySelectorAll('[data-prev]')];
    const nextButtons = [...document.querySelectorAll('[data-next]')];
    const notePanels = [...document.querySelectorAll('[data-presenter-notes]')];
    let current = 0;
    let showNotes = false;
    let presenting = false;

    const show = (index) => {
      current = Math.max(0, Math.min(slides.length - 1, index));
      slides.forEach((slide, i) => {
        const active = i === current;
        slide.hidden = !active;
        slide.setAttribute('aria-hidden', String(!active));
        if ('inert' in slide) slide.inert = !active;
      });
      progress.forEach((node) => {
        node.textContent = `${current + 1} / ${slides.length}`;
        if (node.getAttribute('role') === 'progressbar') {
          node.setAttribute('aria-valuenow', String(current + 1));
          node.setAttribute('aria-valuemax', String(slides.length));
        }
      });
      prevButtons.forEach((btn) => { btn.disabled = current === 0; });
      nextButtons.forEach((btn) => { btn.disabled = current === slides.length - 1; });
      deck.dispatchEvent(new CustomEvent('presentation:slidechange', {
        detail: { index: current, count: slides.length, slide: slides[current] }, bubbles: true
      }));
    };
    const notes = () => {
      showNotes = !showNotes;
      notePanels.forEach((panel) => { panel.hidden = !showNotes; });
      document.querySelectorAll('[data-notes-toggle]').forEach((btn) =>
        btn.setAttribute('aria-pressed', String(showNotes)));
    };
    const present = () => {
      presenting = !presenting;
      deck.classList.toggle('is-presenting', presenting);
      document.querySelectorAll('[data-present]').forEach((btn) =>
        btn.setAttribute('aria-pressed', String(presenting)));
    };
    const fullscreen = () => {
      if (document.fullscreenElement) {
        document.exitFullscreen?.().catch(() => {});
      } else {
        deck.requestFullscreen?.().catch(() => {});
      }
    };
    document.querySelectorAll('[data-prev]').forEach(btn =>
      btn.addEventListener('click', () => show(current - 1)));
    document.querySelectorAll('[data-next]').forEach(btn =>
      btn.addEventListener('click', () => show(current + 1)));
    document.querySelectorAll('[data-goto-slide]').forEach(btn =>
      btn.addEventListener('click', () => {
        const n = Number.parseInt(btn.dataset.gotoSlide, 10);
        if (Number.isInteger(n)) show(n);
      }));
    document.querySelectorAll('[data-notes-toggle]').forEach(btn =>
      btn.addEventListener('click', notes));
    document.querySelectorAll('[data-present]').forEach(btn =>
      btn.addEventListener('click', present));
    document.querySelectorAll('[data-fullscreen]').forEach(btn =>
      btn.addEventListener('click', fullscreen));
    notePanels.forEach(panel => { panel.hidden = true; });
    document.addEventListener('keydown', (event) => {
      if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey) return;
      const t = event.target;
      if (t?.closest?.('input, textarea, select, [contenteditable="true"]')) return;
      const tag = event.code || event.key;
      if (['ArrowRight', 'ArrowDown', 'PageDown', 'Space'].includes(tag)) {
        event.preventDefault(); show(current + 1);
      } else if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(tag)) {
        event.preventDefault(); show(current - 1);
      } else if (tag === 'Home') {
        event.preventDefault(); show(0);
      } else if (tag === 'End') {
        event.preventDefault(); show(slides.length - 1);
      } else if (event.key.toLowerCase() === 'n') notes();
      else if (event.key.toLowerCase() === 'p') present();
      else if (event.key.toLowerCase() === 'f') fullscreen();
    });
    show(0);
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
