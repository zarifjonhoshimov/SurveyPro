const topbar = document.querySelector('.topbar');

window.addEventListener('scroll', () => {
  if (!topbar) return;
  topbar.style.borderBottomColor = window.scrollY > 24
    ? 'rgba(99, 102, 241, 0.35)'
    : 'rgba(255, 255, 255, 0.08)';
});
