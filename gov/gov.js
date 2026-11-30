(function () {
  // Copy buttons copy the exact one-line command.
  document.querySelectorAll(".cmd").forEach(function (box) {
    var pre = box.querySelector("pre"), btn = box.querySelector("button"), label = box.querySelector(".label");
    if (!btn) return;
    var text = pre.textContent;
    function done() {
      btn.textContent = "Copied";
      if (label) label.textContent = "Now paste it into the window and press Enter";
      setTimeout(function () { btn.textContent = "Copy command"; }, 2000);
    }
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      var ok = false; try { ok = document.execCommand("copy"); } catch (e) {}
      document.body.removeChild(ta);
      if (ok) done(); else { var r = document.createRange(); r.selectNodeContents(pre); var s = getSelection(); s.removeAllRanges(); s.addRange(r); btn.textContent = "Selected"; }
    }
    btn.addEventListener("click", function () {
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fallback);
      else fallback();
    });
  });

  // Tabs, as in govuk-frontend: real tabs from 641px wide, plain sections below.
  var wide = window.matchMedia("(min-width: 641px)");
  document.querySelectorAll("[data-tabs]").forEach(function (root) {
    var links = Array.prototype.slice.call(root.querySelectorAll(".tabs-list a"));
    var panels = links.map(function (a) { return document.getElementById(a.hash.slice(1)); });
    var list = root.querySelector(".tabs-list");
    function setup() {
      if (wide.matches) {
        list.setAttribute("role", "tablist");
        links.forEach(function (a, i) {
          a.setAttribute("role", "tab"); a.setAttribute("aria-controls", panels[i].id);
          a.parentNode.setAttribute("role", "presentation");
          panels[i].setAttribute("role", "tabpanel");
        });
        var cur = root.getAttribute("data-current") || panels[0].id;
        show(cur, false);
      } else {
        list.removeAttribute("role");
        links.forEach(function (a, i) {
          a.removeAttribute("role"); a.removeAttribute("aria-selected"); a.removeAttribute("tabindex");
          a.parentNode.removeAttribute("role"); a.parentNode.classList.remove("selected");
          panels[i].removeAttribute("role"); panels[i].classList.remove("hidden");
        });
      }
    }
    function show(id, focus) {
      root.setAttribute("data-current", id);
      if (!wide.matches) return;
      links.forEach(function (a, i) {
        var on = panels[i].id === id;
        a.setAttribute("aria-selected", on ? "true" : "false");
        a.tabIndex = on ? 0 : -1;
        a.parentNode.classList.toggle("selected", on);
        panels[i].classList.toggle("hidden", !on);
        if (on && focus) a.focus();
      });
    }
    links.forEach(function (a, i) {
      a.addEventListener("click", function (e) {
        if (!wide.matches) return;
        e.preventDefault(); show(panels[i].id, false);
        if (history.replaceState) history.replaceState(null, "", a.hash);
      });
      a.addEventListener("keydown", function (e) {
        if (!wide.matches) return;
        var d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (d) { e.preventDefault(); show(panels[(i + d + panels.length) % panels.length].id, true); }
      });
    });
    root.showTab = show;
    if (wide.addEventListener) wide.addEventListener("change", setup); else if (wide.addListener) wide.addListener(setup);

    // Start on the visitor's computer (or the one named in the address).
    var ua = navigator.userAgent || "", plat = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
    var mobile = /iPhone|iPad|iPod|Android/i.test(ua), guess = null;
    if (!mobile) {
      if (/Win/i.test(plat + ua)) guess = "windows";
      else if (/Mac/i.test(plat + ua)) guess = "mac";
      else if (/Linux|X11|CrOS/i.test(plat + ua)) guess = "linux";
    }
    var hash = (location.hash || "").slice(1);
    var ids = panels.map(function (p) { return p.id; });
    if (ids.indexOf(hash) > -1) root.setAttribute("data-current", hash);
    else if (guess && ids.indexOf(guess) > -1) root.setAttribute("data-current", guess);
    setup();
    var note = document.getElementById("detected");
    if (note && guess) {
      note.querySelector(".body p").textContent = "It looks like you’re using " + { mac: "a Mac", windows: "Windows", linux: "Linux" }[guess] + ", so those steps are shown first.";
      note.hidden = false;
    } else if (note && mobile) {
      note.querySelector(".body p").textContent = "You’re on a phone. Choose the computer you’ll install it on.";
      note.hidden = false;
    }
  });
})();
