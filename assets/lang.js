// Lingua del sito. La pagina dice quali lingue ha in <html data-langs="it en fr es"> (senza: italiano e inglese).
// Si ricorda la scelta; la prima volta usa quella del browser; se la pagina non ha quella lingua usa l'inglese.
(function () {
  var root = document.documentElement;
  var langs = (root.getAttribute('data-langs') || 'it en').split(/\s+/);
  var saved = null;
  try { saved = localStorage.getItem('lg_lang'); } catch (e) {}
  var browser = (navigator.language || 'en').toLowerCase().slice(0, 2);
  var lang = langs.indexOf(saved) >= 0 ? saved : (langs.indexOf(browser) >= 0 ? browser : (langs.indexOf('en') >= 0 ? 'en' : langs[0]));
  root.setAttribute('lang', lang);

  function set(l) {
    lang = l;
    root.setAttribute('lang', l);
    try { localStorage.setItem('lg_lang', l); } catch (e) {}
    document.querySelectorAll('[data-lang-current]').forEach(function (s) { s.textContent = l.toUpperCase(); });
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-current', b.getAttribute('data-set-lang') === l ? 'true' : 'false'); });
  }

  document.addEventListener('DOMContentLoaded', function () {
    set(lang);
    // pagine con due lingue (privacy): il tasto passa dall'italiano all'inglese e viceversa
    document.querySelectorAll('[data-lang-toggle]').forEach(function (b) {
      b.addEventListener('click', function () { set(lang === 'it' ? 'en' : 'it'); });
    });
    // menu delle lingue
    document.querySelectorAll('.lang-menu').forEach(function (m) {
      var open = m.querySelector('[data-lang-open]'), list = m.querySelector('.lang-list');
      function show(v) { list.hidden = !v; open.setAttribute('aria-expanded', v ? 'true' : 'false'); }
      open.addEventListener('click', function (e) { e.stopPropagation(); show(list.hidden); });
      m.querySelectorAll('[data-set-lang]').forEach(function (b) {
        b.addEventListener('click', function () { set(b.getAttribute('data-set-lang')); show(false); });
      });
      document.addEventListener('click', function (e) { if (!m.contains(e.target)) show(false); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape') show(false); });
    });
    var y = document.getElementById('year');
    if (y) y.textContent = new Date().getFullYear();
  });
})();
