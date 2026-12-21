'use strict';
// Keep links to the previous single-page portfolio useful.
const legacyRoutes = {
  '#projects': 'projects.html', '#experience': 'experience.html',
  '#contact': 'connect.html', '#connect': 'connect.html',
  '#boreal-bound': 'projects.html#boreal-bound', '#front-office': 'projects.html#front-office'
};
function followLegacyLink() {
  if ((location.pathname === '/' || location.pathname === '/index.html') && legacyRoutes[location.hash]) location.replace(legacyRoutes[location.hash]);
}
followLegacyLink();
window.addEventListener('hashchange', followLegacyLink);
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
if (!reducedMotion.matches && document.querySelector('main').animate) {
  document.querySelector('main').animate([{opacity: 0.65}, {opacity: 1}], {duration: 180, easing: 'ease-out'});
}

const cleanAddress = new URL(location.href);
cleanAddress.searchParams.delete('v');
if (cleanAddress.pathname === '/index.html') cleanAddress.pathname = '/';
if (cleanAddress.href !== location.href) history.replaceState(history.state, '', cleanAddress);
