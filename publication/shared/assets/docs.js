// Only enhance controls that have a working static alternative.
(() => {
  const $ = selector => document.querySelector(selector);
  const dialog = $('#doc-search');
  if (!dialog) return;
  const side = $('.doc-side');
  const drawer = $('#drawer');
  const menu = $('#open-menu');
  const close = $('#close-menu');
  const sections = $('.sections');
  const nav = $('.doc-nav');
  const input = $('#doc-query');
  const results = $('#doc-results');
  const status = $('#doc-status');
  const retry = $('#retry-search');
  const scopes = [...dialog.querySelectorAll('.scopes button')];
  const { resource, prefix, version } = dialog.dataset;
  const origins = new Map([...document.querySelectorAll('.doc-band a')].map(a =>
    [a.dataset.site, a.dataset.site === resource ? location.origin : a.origin]));
  const labels = { standards: 'Standards', handbook: 'Handbook', anki: 'Anki Deck' };

  menu.hidden = false;
  function revealActive(container = nav) {
    const active = container.querySelector('[aria-current]');
    if (!active?.getClientRects().length || !container.clientHeight) return;
    const rect = active.getBoundingClientRect();
    const top = container.getBoundingClientRect().top;
    const offset = rect.top - top;
    const height = Math.min(container.clientHeight, innerHeight - top);
    if (offset < 0 || offset + rect.height > height) {
      container.scrollTop += offset - (height - rect.height) / 2;
    }
  }
  function resize() {
    const mobile = menu.getClientRects().length > 0;
    if (mobile !== drawer.contains(side)) {
      if (drawer.open) drawer.close();
      close.hidden = !mobile;
      if (mobile) drawer.append(side);
      else drawer.after(side);
    }
    revealActive();
  }
  resize();
  // Changing the text size can cross the rem breakpoint without a window resize.
  // Moving the sidebar changes layout. Wait until observer delivery has finished.
  new ResizeObserver(() => requestAnimationFrame(resize)).observe(menu);
  addEventListener('resize', resize);
  menu.onclick = () => {
    resize();
    if (sections) sections.open = false;
    drawer.showModal();
    revealActive();
  };
  // Let the browser scroll to fragment targets and resume keyboard navigation there.
  function prepareFragment(link) {
    if (!link.hash || link.origin !== location.origin || link.pathname !== location.pathname) return;
    const target = document.getElementById(link.hash.slice(1));
    if (target && target.tabIndex < 0) target.tabIndex = -1;
  }
  let menuLink = false;
  drawer.addEventListener('close', () => {
    if (!menuLink && !dialog.open && menu.getClientRects().length) menu.focus({preventScroll: true});
    menuLink = false;
  });
  close.onclick = () => drawer.close();
  drawer.addEventListener('click', event => {
    const link = event.target.closest('a');
    if (link) {
      prepareFragment(link);
      menuLink = true;
      drawer.close();
    }
  });
  for (const modal of [dialog, drawer]) {
    modal.addEventListener('click', e => {
      if (e.target !== modal) return;
      const rect = modal.getBoundingClientRect();
      if (e.clientX < rect.left || e.clientX > rect.right ||
          e.clientY < rect.top || e.clientY > rect.bottom) modal.close();
    });
  }
  if (sections) {
    const dismiss = e => {
      if (!sections.contains(e.target)) sections.open = false;
    };
    document.addEventListener('pointerdown', dismiss);
    // WebKit can focus main during a tap, before the link receives its click.
    sections.addEventListener('keydown', e => {
      if (e.key === 'Tab') requestAnimationFrame(() => {
        if (!sections.contains(document.activeElement)) sections.open = false;
      });
    });
    sections.addEventListener('click', e => {
      const link = e.target.closest('a');
      if (link) {
        prepareFragment(link);
        sections.open = false;
      }
    });
    sections.addEventListener('toggle', () => {
      if (!sections.open) return;
      const panel = sections.querySelector('nav');
      // On short screens, scroll the toolbar up to the header to make room.
      const hidden = panel.getBoundingClientRect().bottom - innerHeight;
      // Only a pinned header limits the room; an unpinned one scrolls away.
      const bar = $('.ht-header');
      const header = getComputedStyle(bar).position === 'sticky' ?
        Math.max(0, bar.getBoundingClientRect().bottom) : 0;
      const room = sections.parentElement.getBoundingClientRect().top - header;
      if (hidden > 0 && room > 0) scrollBy({top: Math.min(hidden, room), behavior: 'instant'});
      revealActive(panel);
    });
    document.addEventListener('keydown', e => {
      if (e.key !== 'Escape' || !sections.open) return;
      sections.open = false;
      sections.querySelector('summary').focus();
    });
  }
  const outline = [...document.querySelectorAll('.doc-outline nav a')];
  const compact = [...document.querySelectorAll('.sections nav a')];
  const targets = outline.map(link => document.getElementById(decodeURIComponent(link.hash.slice(1))));
  // Standards has an in-page index. The other resources have separate browse pages.
  const indexLink = nav.querySelector(':scope > a[href$="/#browse"]');
  const overview = indexLink && nav.querySelector(':scope > a[aria-current="page"]');
  let visible = [];
  let highlighted = -1;
  function highlight(event) {
    const top = parseFloat(getComputedStyle(targets[0]).scrollMarginTop) + 4;
    const atEnd = scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
    const linked = visible.find(i => outline[i].hash === location.hash);
    let active = visible.findLast(i => targets[i].getBoundingClientRect().top <= top);
    if (atEnd && linked !== undefined && targets[linked].getBoundingClientRect().top >= top - 8) {
      active = linked;
    } else if (atEnd && scrollY > 0) {
      active = visible.at(-1);
    }
    // A closed card starts with a question, before any of its answer sections.
    active ??= visible[0] === 0 ? 0 : -1;
    if (active === highlighted && event?.type !== 'resize') return;
    highlighted = active;
    if (overview) {
      if (outline[active]?.hash === indexLink.hash) {
        overview.removeAttribute('aria-current');
        indexLink.setAttribute('aria-current', 'location');
      } else {
        indexLink.removeAttribute('aria-current');
        overview.setAttribute('aria-current', 'page');
      }
    }
    for (const links of [outline, compact]) {
      links.forEach((link, i) => {
        if (i === active) link.setAttribute('aria-current', 'location');
        else link.removeAttribute('aria-current');
      });
    }
    const rail = $('.doc-outline nav');
    if (!rail.contains(document.activeElement)) revealActive(rail);
  }
  function refreshOutline() {
    visible = [];
    targets.forEach((target, i) => {
      // Filtered sections disappear. Links into closed disclosures must stay usable.
      const hidden = target.hidden;
      outline[i].hidden = compact[i].hidden = hidden;
      if (!hidden && !target.closest('details:not([open])')) visible.push(i);
    });
    highlight();
  }
  if (outline.length && targets.every(Boolean)) {
    refreshOutline();
    const filters = new MutationObserver(refreshOutline);
    targets.forEach(target => filters.observe(target, {attributes: true, attributeFilter: ['hidden']}));
    addEventListener('scroll', highlight, { passive: true });
    addEventListener('hashchange', highlight);
    addEventListener('resize', highlight);
    // Opening an answer from a fragment changes the outline without necessarily scrolling.
    document.querySelectorAll('.doc-content details').forEach(el => el.addEventListener('toggle', refreshOutline));
  }
  const copy = $('#copy-link');
  copy.hidden = false;
  copy.onclick = async () => {
    try {
      await navigator.clipboard.writeText(location.href);
      copy.textContent = 'Link copied';
      setTimeout(() => { copy.textContent = 'Copy page link'; }, 2000);
    } catch { window.prompt('Copy page link', location.href); }
  };
  const tables = new ResizeObserver(entries => requestAnimationFrame(() => {
    for (const {target} of entries) {
      target.previousElementSibling.hidden = target.scrollWidth <= target.clientWidth;
    }
  }));
  document.querySelectorAll('.std-table-scroll').forEach(table => tables.observe(table));

  // Search uses a fixed endpoint per site. No user-entered text leaves this page.
  const cache = new Map();
  let global = false;
  let generation = 0;
  function validate(index, site, edition, local) {
    if (index.schema !== 1 || index.site !== site || !/^v\d+\.\d+\.\d+$/.test(index.version) ||
        (local && index.version !== version) || !Array.isArray(index.entries) ||
        !index.entries.length || index.entries.length !== index.count) throw Error('Bad index');
    const ids = new Set();
    for (const item of index.entries) {
      if (!item.id || typeof item.id !== 'string' || ids.has(item.id) ||
          typeof item.title !== 'string' || !item.title || typeof item.text !== 'string' ||
          (item.section !== undefined && typeof item.section !== 'string') ||
          typeof item.path !== 'string' || !item.path.startsWith(edition + '/') ||
          !/^\/[a-zA-Z0-9_./-]*(#[a-zA-Z0-9_.-]+)?$/.test(item.path) ||
          item.path.includes('//') || item.path.includes('..')) throw Error('Bad entry');
      ids.add(item.id);
    }
    return index;
  }
  async function fetchIndex(site, edition, local) {
    const url = origins.get(site) + edition + '/resources-search/v1.json';
    // A page can stay open across a release. Its edition and Latest may then
    // resolve to different versions at the same unversioned endpoint.
    const key = (local ? version : 'latest') + ':' + url;
    if (cache.has(key)) return cache.get(key);
    const request = (async () => {
      const controller = new AbortController();
      const timer = setTimeout(() => controller.abort(), 6000);
      try {
        const response = await fetch(url, { signal: controller.signal, credentials: 'omit', redirect: 'error' });
        if (!response.ok || !response.body) throw Error('Unavailable');
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let bytes = 0, json = '';
        while (true) {
          const {done, value} = await reader.read();
          if (done) break;
          bytes += value.length;
          if (bytes > 4 * 1024 * 1024) {
            controller.abort();
            throw Error('Oversized index');
          }
          json += decoder.decode(value, {stream: true});
        }
        return validate(JSON.parse(json + decoder.decode()), site, edition, local);
      } finally { clearTimeout(timer); }
    })();
    cache.set(key, request);
    try { return await request; }
    catch (error) { cache.delete(key); throw error; }
  }

  function matches(entries, query) {
    const words = query.split(/\s+/);
    const found = [];
    for (const entry of entries) {
      const title = entry.title.toLowerCase();
      const section = (entry.section || '').toLowerCase();
      const text = entry.text.toLowerCase();
      const combined = [title, section, text].join(' ');
      if (!words.every(word => combined.includes(word))) continue;
      const rank = title === query && !section ? 0 : section === query ? 1 :
        title.includes(query) && !section ? 2 : section.includes(query) ? 3 :
        text.includes(query) ? 4 : 5;
      found.push({entry, rank});
    }
    return found.sort((a, b) => a.rank - b.rank);
  }
  function resultLink(site, entry, query) {
    const link = document.createElement('a');
    link.href = origins.get(site) + entry.path;
    link.textContent = entry.section ? entry.title + ' › ' + entry.section : entry.title;
    const excerpt = document.createElement('small');
    // Show reading text: drop the page title and byline, then Markdown punctuation.
    const content = entry.text.replace(/^# .*\n+(\*\*[^\n]* · v[\d.]+\*\*\n+)?/, '')
      .replace(/^ *(```|~~~).*$/gm, '')
      .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
      .replace(/^\|[ :|-]*-[ :|-]*\|$/gm, '')
      .replace(/^\|(.*)\|$/gm, (_, row) => row.split('|').map(cell => cell.trim()).filter(Boolean).join(' · '))
      .replace(/^ *([-*+]|\d+\.) +/gm, '')
      .replace(/^#+ +/gm, '').replace(/\*\*|`/g, '').replace(/\s+/g, ' ').replace(/^[# ]+/, '');
    const position = content.toLowerCase().indexOf(query);
    const start = Math.max(0, position - 36);
    const end = Math.min(content.length, Math.max(start + 138, position + query.length));
    if (position < 0) excerpt.textContent = content.slice(0, end);
    else {
      const mark = document.createElement('mark');
      mark.textContent = content.slice(position, position + query.length);
      // The first part of the lead-in is hidden while the keyboard is up.
      const near = Math.max(start, position - 12);
      const lead = document.createElement('span');
      lead.className = 'lead';
      lead.textContent = (start ? '…' : '') + content.slice(start, near);
      if (lead.textContent) excerpt.append(lead);
      excerpt.append(content.slice(near, position), mark,
        content.slice(position + query.length, end));
    }
    if (end < content.length) excerpt.append('…');
    link.append(excerpt);
    return link;
  }
  async function search() {
    const ticket = ++generation;
    const query = input.value.trim().toLowerCase();
    results.replaceChildren();
    results.scrollTop = 0;
    retry.hidden = true;
    if (!query) {
      status.textContent = 'Enter a word or phrase to search.';
      return;
    }
    const sites = global ? [...origins.keys()] : [resource];
    let pending = sites.length, count = 0;
    const failed = [];
    status.textContent = 'Searching…';
    await Promise.all(sites.map(async site => {
      const group = document.createElement('div');
      results.append(group);
      try {
        const index = await fetchIndex(site, global ? '' : prefix, !global);
        if (ticket !== generation) return;
        const found = matches(index.entries, query);
        if (found.length) {
          count += found.length;
          const heading = document.createElement('h2');
          heading.textContent = labels[site] + ' ' + index.version + ' · ' + found.length;
          group.append(heading);
          const limit = global ? 2 : 20;
          for (const {entry} of found.slice(0, limit)) group.append(resultLink(site, entry, query));
          if (found.length > limit) {
            const more = document.createElement('button');
            more.textContent = 'Show all ' + found.length + ' matches in ' + labels[site];
            more.onclick = () => {
              const rest = found.slice(limit).map(({entry}) => resultLink(site, entry, query));
              more.replaceWith(...rest);
              rest[0].focus();
            };
            group.append(more);
          }
        }
      } catch {
        if (ticket !== generation) return;
        failed.push(labels[site]);
        retry.hidden = false;
      }
      pending--;
      const summary = count ? count + (count === 1 ? ' match.' : ' matches.') :
        pending ? '' : failed.length ? '' : 'No matches. Try another term.';
      status.textContent = [summary, pending ? 'Searching…' : '',
        failed.length ? 'Unavailable: ' + failed.join(', ') + '.' : ''].filter(Boolean).join(' ');
    }));
  }
  function setScope(all) {
    global = all;
    scopes.forEach((button, i) => button.setAttribute('aria-pressed', String(i === Number(all))));
    input.placeholder = all ? 'Search all resources' : 'Search ' + labels[resource];
    input.focus();
    search();
  }
  // The on-screen keyboard covers part of the page without resizing it.
  // Keep the search dialog inside the part that is still visible.
  const viewport = window.visualViewport;
  function fitSearch() {
    if (!viewport) return;
    const covered = dialog.open && viewport.scale < 1.01 &&
      document.documentElement.clientHeight - viewport.height > 100;
    if (covered) dialog.dataset.keyboard = viewport.height < 320 ? 'short' : 'open';
    else delete dialog.dataset.keyboard;
    dialog.style.marginTop = covered ? viewport.offsetTop + 'px' : '';
    dialog.style.height = dialog.style.maxHeight = covered ? viewport.height + 'px' : '';
  }
  viewport?.addEventListener('resize', fitSearch);
  viewport?.addEventListener('scroll', fitSearch);
  let opener;
  function openSearch(event) {
    opener = drawer.open ? menu : event?.currentTarget || document.activeElement;
    if (drawer.open) drawer.close();
    if (sections) sections.open = false;
    dialog.showModal();
    setScope(false);
    input.select();
    fitSearch();
  }
  document.querySelectorAll('[data-search]').forEach(button => {
    button.hidden = false;
    button.onclick = openSearch;
  });
  scopes.forEach((button, i) => { button.onclick = () => setScope(i === 1); });
  retry.onclick = () => { input.focus(); search(); };
  input.oninput = search;
  results.onclick = e => {
    const link = e.target.closest('a');
    if (link) {
      prepareFragment(link);
      opener = null;
      dialog.close();
    }
  };
  dialog.addEventListener('close', () => {
    generation++;
    fitSearch();
    if (opener?.isConnected) opener.focus({preventScroll: true});
  });
  dialog.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !e.isComposing) {
      e.preventDefault();
      dialog.close();
      return;
    }
    const links = [...results.querySelectorAll('a, button')];

    if (e.key === 'Enter' && e.target === input) {
      e.preventDefault();
      links[0]?.click();
    }
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    e.preventDefault();
    const i = links.indexOf(document.activeElement);
    const next = i + (e.key === 'ArrowDown' ? 1 : -1);
    (next < 0 || next >= links.length ? input : links[next]).focus();
  });
  document.addEventListener('keydown', e => {
    if (e.defaultPrevented || e.altKey || e.isComposing || dialog.open ||
        e.target.isContentEditable || e.target.closest('input,textarea,select')) return;
    if ((e.key === '/' && !e.metaKey && !e.ctrlKey) ||
        (e.key.toLowerCase() === 'k' && (e.metaKey || e.ctrlKey))) {
      e.preventDefault();
      openSearch();
    }
  });
  if ((resource === 'standards' && ['#search-panel', '#standard-search'].includes(location.hash)) ||
      (resource === 'handbook' && location.hash === '#search')) openSearch();
})();
