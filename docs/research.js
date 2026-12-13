const contentsLinks = Array.from(document.querySelectorAll('.contents a'));
const paperSections = contentsLinks.map(link => document.getElementById(link.hash.slice(1)));
let currentIndex = 0;
let scheduled = false;

function updateContents() {
  scheduled = false;
  const readingLine = Math.min(window.innerHeight * 0.28, 160);
  let nextIndex = 0;
  for (const [index, section] of paperSections.entries()) {
    if (section.getBoundingClientRect().top <= readingLine) nextIndex = index;
  }
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
    nextIndex = paperSections.length - 1;
  }
  if (nextIndex === currentIndex) return;
  contentsLinks[currentIndex].removeAttribute('aria-current');
  contentsLinks[nextIndex].setAttribute('aria-current', 'location');
  currentIndex = nextIndex;
}

function scheduleContentsUpdate() {
  if (scheduled) return;
  scheduled = true;
  requestAnimationFrame(updateContents);
}

window.addEventListener('scroll', scheduleContentsUpdate, {passive: true});
window.addEventListener('resize', scheduleContentsUpdate);
window.addEventListener('hashchange', scheduleContentsUpdate);
window.addEventListener('load', scheduleContentsUpdate);
scheduleContentsUpdate();
