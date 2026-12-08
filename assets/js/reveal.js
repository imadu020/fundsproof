/* FundsProof scroll reveal — one motion system; content visible with JS off
   (the .reveal class is only added by this script), disabled under
   prefers-reduced-motion. */
(function () {
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var els = document.querySelectorAll("main section, main h2, .note-box, .warn-box, .tool");
  if (!("IntersectionObserver" in window) || !els.length) return;
  els.forEach(function (el, i) { el.classList.add("reveal"); el.style.transitionDelay = (i % 4) * 60 + "ms"; });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.08 });
  els.forEach(function (el) { io.observe(el); });
})();
