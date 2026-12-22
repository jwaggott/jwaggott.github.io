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

// Return to the page that opened the résumé; direct visits fall back to home.
const resumeBack = document.querySelector('#resume-back');
if (resumeBack && document.referrer) {
  try {
    const previous = new URL(document.referrer);
    const portfolioPages = ['/', '/index.html', '/connect.html', '/experience.html', '/projects.html'];
    if (previous.origin === location.origin && portfolioPages.includes(previous.pathname)) {
      resumeBack.href = previous.pathname + previous.search + previous.hash;
      resumeBack.addEventListener('click', event => {
        if (history.length > 1 && event.button === 0 && !event.ctrlKey && !event.metaKey && !event.shiftKey && !event.altKey) {
          event.preventDefault();
          history.back();
        }
      });
    }
  } catch { /* The home link remains usable if there is no valid referrer. */ }
}
