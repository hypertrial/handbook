(function () {
  "use strict";

  document.documentElement.classList.add('handbook-js');
  var filters = Array.prototype.slice.call(document.querySelectorAll('[data-family-filter]'));
  var sidebarLinks = Array.prototype.slice.call(document.querySelectorAll('[data-term-link]'));
  var indexTerms = Array.prototype.slice.call(document.querySelectorAll('[data-index-term]'));
  var count = document.querySelector('.handbook-count');
  var reset = document.querySelector('.handbook-reset');
  var empty = document.querySelector('.handbook-empty');
  var overviewCount = document.querySelector('.handbook-overview-count');
  var overviewReset = document.querySelector('.handbook-overview-reset');
  var overviewEmpty = document.querySelector('.handbook-overview-empty');
  var letters = document.querySelector('.letters');

  function apply() {
    var selected = filters.filter(function (filter) { return filter.checked; }).map(function (filter) { return filter.getAttribute('data-family-filter'); });
    var shown = 0;
    sidebarLinks.forEach(function (link) {
      link.hidden = selected.indexOf(link.getAttribute('data-family')) === -1;
      if (!link.hidden) shown += 1;
    });
    indexTerms.forEach(function (entry) { entry.hidden = selected.indexOf(entry.getAttribute('data-family')) === -1; });
    document.querySelectorAll('[data-letter-group]').forEach(function (group) {
      group.hidden = !group.querySelector('[data-term-link]:not([hidden])');
    });
    document.querySelectorAll('[data-index-group]').forEach(function (group) {
      group.hidden = !group.querySelector('[data-index-term]:not([hidden])');
      var link = document.querySelector('.letters a[href="#' + group.id + '"]');
      if (link) link.hidden = group.hidden;
    });
    if (count) count.textContent = shown + ' of ' + sidebarLinks.length + ' terms';
    if (reset) reset.hidden = selected.length === filters.length;
    if (empty) empty.hidden = shown > 0;
    if (overviewCount) overviewCount.textContent = shown + ' of ' + sidebarLinks.length + ' terms';
    if (overviewReset) overviewReset.hidden = selected.length === filters.length;
    if (overviewEmpty) overviewEmpty.hidden = shown > 0;
    if (letters) letters.hidden = shown === 0;
  }

  function resetFilters() {
    filters.forEach(function (filter) { filter.checked = true; });
    apply();
  }
  filters.forEach(function (filter) { filter.addEventListener('change', apply); });
  if (reset) reset.addEventListener('click', function () {
    resetFilters();
    if (filters[0]) filters[0].focus();
  });
  if (overviewReset) overviewReset.addEventListener('click', function () {
    resetFilters();
    var heading = document.getElementById('top');
    if (heading) heading.focus({ preventScroll: true });
  });

  function followLegacyFragment() {
    if (!window.location.hash) return;
    var id;
    try { id = decodeURIComponent(window.location.hash.slice(1)); } catch (error) { return; }
    var target = document.getElementById(id);
    // Only index term links are redirects. Letter and unknown anchors stay in place.
    if (target && target.matches('[data-index-term] > a[id]')) {
      window.location.replace(target.href);
      return;
    }
    if (target && target.matches('[data-index-group]')) {
      if (target.hidden) resetFilters();
      target.scrollIntoView();
    }
  }
  window.addEventListener('hashchange', followLegacyFragment);
  document.addEventListener('click', function (event) {
    var link = event.target.closest('a[href^="#group-"]');
    if (link && link.hash === window.location.hash) followLegacyFragment();
  });
  apply();
  followLegacyFragment();
})();
