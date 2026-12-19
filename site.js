'use strict';
// Navigation and content work without JavaScript. Motion is a brief enhancement.
document.documentElement.classList.add('enhanced');
const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');
for (const link of document.querySelectorAll('a[href^="#"]')) {
  link.addEventListener('click', () => {
    const target = document.getElementById(link.hash.slice(1));
    if (!target) return;
    target.setAttribute('tabindex', '-1');
    target.focus({preventScroll: true});
    if (!motionPreference.matches && target.animate) {
      for (const animation of target.getAnimations()) animation.cancel();
      target.animate([{opacity: 0.72}, {opacity: 1}], {duration: 180, easing: 'ease-out'});
    }
  });
}
