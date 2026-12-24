/* Klickschutz: Die Seite darf nicht unsichtbar in fremde Seiten eingebettet werden.
   GitHub Pages kann dafür keinen Header setzen, daher hier im Browser. Eigene Seiten dürfen einbetten. */
(function () {
  if (window.top === window.self) return;
  var same = false;
  try { same = window.top.location.origin === location.origin; } catch (e) { same = false; }
  if (same) return;
  document.documentElement.style.visibility = "hidden";
  try { window.top.location.replace(location.href); } catch (e) {}
})();
