/* All reports remain present in HTML for non-JS readers. */
(function () {
  'use strict';
  var tools = document.getElementById('tracker-tools'), query = document.getElementById('tracker-search'), clear = document.getElementById('tracker-clear'), filters = document.getElementById('tf'), status = document.getElementById('tracker-count');
  if (!tools || !query || !clear || !filters || !status) return;
  var groups = [Array.from(document.querySelectorAll('#latest-reports .card')), Array.from(document.querySelectorAll('article.inc')), Array.from(document.querySelectorAll('.stories .story'))];
  var active = 'all', buttons = Array.from(filters.querySelectorAll('button[data-f]'));
  function normalise(value) { return value.toLowerCase().replace(/\s+/g, ' ').trim(); }
  function render() {
    var words = normalise(query.value).split(' ').filter(Boolean);
    var counts = groups.map(function (items, index) {
      var visible = 0;
      items.forEach(function (item) {
        var value = normalise(item.textContent);
        var match = words.every(function (word) { return value.indexOf(word) !== -1; });
        var sector = index !== 1 || active === 'all' || item.dataset.cat === active;
        item.hidden = !(match && sector);
        // Also set inline display for clients that still have the old cached stylesheet.
        item.style.display = item.hidden ? 'none' : '';
        if (!item.hidden) visible++;
      });
      return visible;
    });
    buttons.forEach(function (btn) { var selected = btn.dataset.f === active; btn.classList.toggle('on', selected); btn.setAttribute('aria-pressed', String(selected)); });
    status.textContent = counts[0] + ' source-checked reports · ' + counts[1] + ' historical summaries · ' + counts[2] + ' news headlines match.';
    if (!counts.some(Boolean)) status.textContent += ' No matches. Try another organisation or clear your filters.';
  }
  query.addEventListener('input', render);
  clear.addEventListener('click', function () { query.value = ''; active = 'all'; render(); query.focus(); });
  buttons.forEach(function (btn) { btn.type = 'button'; btn.addEventListener('click', function () { active = btn.dataset.f; render(); }); });
  tools.hidden = false; filters.hidden = false; render();
})();
