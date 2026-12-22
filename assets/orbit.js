// Keep one native video, one set of subtitles, and one accessible fallback link.
(() => {
  const picker = document.querySelector('.top .os-intl-languages');
  const menu = document.querySelector('.top .menu');
  if (picker && menu) {
    document.addEventListener('click', event => {
      if (!picker.contains(event.target)) picker.open = false;
      else if (menu.matches('.open') || menu.querySelector('.drop.open')) {
        document.querySelector('.mega-backdrop')?.click();
      }
    });
    picker.addEventListener('keydown', event => {
      if (event.key === 'Escape' && picker.open) {
        picker.open = false;
        picker.querySelector('summary').focus();
      }
    });
  }
  const play = document.querySelector('.ob-watch');
  const dialog = document.getElementById('ob-film');
  const film = document.querySelector('#promo-video video');
  if (!play || !film || !dialog || !dialog.showModal) return;
  const section = film.parentElement;
  play.setAttribute('aria-haspopup', 'dialog');
  play.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
    event.preventDefault();
    section.style.minHeight = section.offsetHeight + 'px';
    dialog.appendChild(film);
    dialog.showModal();
    if (film.ended) film.currentTime = 0;
    // The native controls remain available when browser policies block playback.
    film.play().catch(() => {});
  });
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => {
    film.pause();
    section.appendChild(film);
    section.style.removeProperty('min-height');
    play.focus({preventScroll: true});
  });
})();
