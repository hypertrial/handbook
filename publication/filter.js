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
  var overview = document.querySelector('[data-handbook-overview]');
  function readFamilyUrl() {
    var selectedFamilies = new URLSearchParams(window.location.search).getAll('family');
    var validFamilies = selectedFamilies.filter(function (family) {
      return filters.some(function (filter) { return filter.getAttribute('data-family-filter') === family; });
    });
    var restricted = validFamilies.length || selectedFamilies.indexOf('none') !== -1;
    filters.forEach(function (filter) {
      filter.checked = !restricted || validFamilies.indexOf(filter.getAttribute('data-family-filter')) !== -1;
    });
  }
  readFamilyUrl();

  function syncFamilyUrl() {
    if (!letters) return;
    var url = new URL(window.location.href);
    url.searchParams.delete('family');
    // A hidden letter hash would restore all families when this URL is reloaded.
    var hash;
    try { hash = decodeURIComponent(url.hash.slice(1)); } catch (error) { hash = ''; }
    var target = document.getElementById(hash);
    if (target && target.matches('[data-index-group]') && target.hidden) url.hash = '';
    var checked = filters.filter(function (filter) { return filter.checked; });
    if (!checked.length) url.searchParams.append('family', 'none');
    else if (checked.length !== filters.length) checked.forEach(function (filter) {
      url.searchParams.append('family', filter.getAttribute('data-family-filter'));
    });
    history.replaceState(history.state, '', url);
  }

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
    syncFamilyUrl();
  }
  filters.forEach(function (filter) { filter.addEventListener('change', function () { apply(); syncFamilyUrl(); }); });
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
    if (overview) {
      var term = sidebarLinks.find(function (link) { return link.getAttribute('data-term-id') === id; });
      if (term) {
        window.location.replace(term.href);
        return;
      }
      var groups = Array.prototype.slice.call(document.querySelectorAll('[data-letter-group] summary'));
      if (id.indexOf('group-') === 0 && groups.some(function (item) { return 'group-' + item.textContent.trim() === id; })) {
        window.location.replace(overview.getAttribute('data-prefix') + '/browse/#' + encodeURIComponent(id));
      }
      return;
    }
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
  window.addEventListener('popstate', function () {
    readFamilyUrl();
    apply();
  });
  window.addEventListener('hashchange', followLegacyFragment);
  document.addEventListener('click', function (event) {
    var link = event.target.closest('a[href^="#group-"]');
    if (link && link.hash === window.location.hash) followLegacyFragment();
  });
  apply();
  followLegacyFragment();
})();
