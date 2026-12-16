/* Adsterra — existing keys only, split/remapped 16 Dec batch7a:
   Native near tool/content, 300x250 mid + end, 728 leader below
   hero/content (never above it, never loaded on phones). */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'4ae448fa70ea122815da670882ba97b2','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/4ae448fa70ea122815da670882ba97b2/invoke.js\"></script>",
    "page-mid": "<script>atOptions={'key':'c5b1dcd3baa244fb9ba91d5ddcfe09b4','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c5b1dcd3baa244fb9ba91d5ddcfe09b4/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'c5b1dcd3baa244fb9ba91d5ddcfe09b4','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/c5b1dcd3baa244fb9ba91d5ddcfe09b4/invoke.js\"></script>",
    "native": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/c47a09eaf58ce2ebb2b20b793e7619b1/invoke.js\"></script><div id=\"container-c47a09eaf58ce2ebb2b20b793e7619b1\"></div>"
  }
};

/* Loader (16 Dec fix): fills any .ad-slot whose data-slot has a code.
   - Slots load ONE AT A TIME. The two banner units share the global
     `atOptions`; injecting both at once let the second unit's config
     overwrite the first before its script ran, so at most one banner
     could show. Sequential loading keeps each config with its script.
   - The "Advertisement" label appears only when an ad actually fills.
   - A slot whose ad never fills removes itself after 20s (was 4.5s,
     which deleted slow-filling ads on mobile connections).
   - A slot hidden by CSS at this width (728px leader on phones) is
     not loaded at all — no invisible impressions. */
(function () {
  var cfg = window.ADS_CONFIG;
  if (!cfg || !cfg.slots) return;
  var queue = Array.prototype.slice.call(document.querySelectorAll(".ad-slot"));

  function filled(el) {
    var ok = false;
    el.querySelectorAll("iframe").forEach(function (f) {
      if (f.offsetHeight > 0) ok = true;
    });
    if (!ok) {
      el.querySelectorAll("[id^='container-']").forEach(function (c) {
        if (c.childElementCount > 0 && c.offsetHeight > 0) ok = true;
      });
    }
    return ok;
  }

  function watch(el) {
    var tries = 0;
    var t = setInterval(function () {
      tries++;
      if (filled(el)) {
        el.classList.add("filled");
        clearInterval(t);
      } else if (tries >= 40) { /* 20s */
        clearInterval(t);
        el.remove();
      }
    }, 500);
  }

  function loadNext() {
    var el = queue.shift();
    if (!el) return;
    var code = cfg.slots[el.getAttribute("data-slot")];
    if (!code || getComputedStyle(el).display === "none") {
      if (!code) el.remove();
      loadNext();
      return;
    }
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    var body = document.createElement("div");
    body.className = "ad-body";
    body.innerHTML = code;
    el.appendChild(label);
    el.appendChild(body);
    watch(el);
    // Re-run scripts in order; wait for each external script to execute
    // before touching the next slot, so `atOptions` is never clobbered.
    var scripts = Array.prototype.slice.call(body.querySelectorAll("script"));
    (function runScript() {
      var old = scripts.shift();
      if (!old) { loadNext(); return; }
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      if (old.textContent) s.textContent = old.textContent;
      var advanced = false;
      function advance() { if (!advanced) { advanced = true; runScript(); } }
      if (s.src) {
        s.onload = advance;
        s.onerror = advance;
        setTimeout(advance, 4000); /* never stall the queue */
      }
      old.replaceWith(s);
      if (!s.src) advance();
    })();
  }
  loadNext();
})();
