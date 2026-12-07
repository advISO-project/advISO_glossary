// Glossary page: full-text search with count, A-Z bar, hash open, copy link.
document.addEventListener('DOMContentLoaded', function () {
  var input = document.getElementById('glossarySearch');
  if (!input) return;
  var clear = document.getElementById('glossaryClear');
  var count = document.getElementById('glossaryCount');
  var empty = document.getElementById('glossaryEmpty');
  var entries = Array.prototype.slice.call(document.querySelectorAll('details.gl-entry'));
  var groups = Array.prototype.slice.call(document.querySelectorAll('section.gl-group'));
  var total = entries.length;

  function filter() {
    var q = input.value.trim().toLowerCase();
    var words = q.split(/\s+/).filter(Boolean);
    var shown = 0;
    entries.forEach(function (e) {
      var text = e.getAttribute('data-search') || '';
      var match = words.every(function (w) { return text.indexOf(w) !== -1; });
      e.hidden = !match;
      if (match) shown++;
    });
    groups.forEach(function (g) {
      var any = g.querySelector('details.gl-entry:not([hidden])');
      g.hidden = !any;
      var link = document.querySelector('.gl-az a[data-letter="' + g.getAttribute('data-letter') + '"]');
      if (link) link.classList.toggle('gl-az-dim', !any);
    });
    count.textContent = q ? 'Showing ' + shown + ' of ' + total + ' terms' : total + ' terms';
    empty.hidden = shown !== 0;
    clear.hidden = !q;
  }
  input.addEventListener('input', filter);
  clear.addEventListener('click', function () { input.value = ''; filter(); input.focus(); });

  function openFromHash() {
    var id = decodeURIComponent(window.location.hash.slice(1));
    if (!id) return;
    var e = document.querySelector('details.gl-entry[data-id="' + id + '"]');
    if (e) { e.open = true; e.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  }
  openFromHash();
  window.addEventListener('hashchange', openFromHash);

  document.querySelectorAll('.gl-copy').forEach(function (b) {
    b.addEventListener('click', function () {
      var url = window.location.href.split('#')[0] + '#' + b.getAttribute('data-target');
      var done = function () { b.textContent = 'Link copied'; setTimeout(function () { b.textContent = 'Copy link'; }, 1600); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, done); else done();
    });
  });
});
