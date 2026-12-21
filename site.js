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

const experienceTabs = [...document.querySelectorAll('[data-experience-tab]')];
if (experienceTabs.length) {
  document.querySelector('.experience-categories').setAttribute('role', 'tablist');
  const panels = [...document.querySelectorAll('[data-experience-panel]')];
  function showCategory(name, updateAddress = false) {
    if (!experienceTabs.some(tab => tab.dataset.experienceTab === name)) name = 'work';
    for (const tab of experienceTabs) {
      const selected = tab.dataset.experienceTab === name;
      tab.setAttribute('role', 'tab'); tab.setAttribute('aria-selected', String(selected));
      tab.setAttribute('aria-controls', tab.dataset.experienceTab); tab.tabIndex = selected ? 0 : -1;
    }
    for (const panel of panels) {
      panel.setAttribute('role', 'tabpanel'); panel.setAttribute('aria-labelledby', 'tab-' + panel.id);
      panel.hidden = panel.id !== name;
    }
    if (updateAddress) history.replaceState(history.state, '', '#' + name);
  }
  experienceTabs.forEach((tab, index) => {
    tab.onclick = event => { event.preventDefault(); showCategory(tab.dataset.experienceTab, true); };
    tab.onkeydown = event => {
      let next = index;
      if (event.key === 'ArrowRight') next = (index + 1) % experienceTabs.length;
      else if (event.key === 'ArrowLeft') next = (index + experienceTabs.length - 1) % experienceTabs.length;
      else if (event.key === 'Home') next = 0;
      else if (event.key === 'End') next = experienceTabs.length - 1;
      else return;
      event.preventDefault(); experienceTabs[next].focus(); showCategory(experienceTabs[next].dataset.experienceTab, true);
    };
  });
  const roleButtons = [...document.querySelectorAll('[data-role-choice]')];
  function showRole(id) {
    document.querySelectorAll('[data-job]').forEach(card => { card.hidden = card.dataset.job !== id; });
    roleButtons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.roleChoice === id)));
    document.querySelector('#mobile-job-choice').value = id;
  }
  roleButtons.forEach(button => button.onclick = () => showRole(button.dataset.roleChoice));
  document.querySelector('#mobile-job-choice').onchange = event => showRole(event.target.value);
  document.querySelector('.experience-board').classList.add('is-interactive');
  showCategory(location.hash.slice(1)); showRole(roleButtons[0].dataset.roleChoice);
  window.addEventListener('hashchange', () => showCategory(location.hash.slice(1)));
}
