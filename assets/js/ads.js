/* FundsProof — ad loader. Adsterra wired 5 Dec 2026 (site 6255116).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Empty slots remove themselves — nothing shows. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'4ae448fa70ea122815da670882ba97b2','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/4ae448fa70ea122815da670882ba97b2/invoke.js\"></script>",
    "page-mid": "<script>atOptions={'key':'c5b1dcd3baa244fb9ba91d5ddcfe09b4','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c5b1dcd3baa244fb9ba91d5ddcfe09b4/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'c5b1dcd3baa244fb9ba91d5ddcfe09b4','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c5b1dcd3baa244fb9ba91d5ddcfe09b4/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/c47a09eaf58ce2ebb2b20b793e7619b1/invoke.js\"></script><div id=\"container-c47a09eaf58ce2ebb2b20b793e7619b1\"></div>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
