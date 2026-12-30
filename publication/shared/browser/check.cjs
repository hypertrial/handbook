// Exercise only generated public files. Remote search fixtures never contact the network.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const { chromium, webkit } = require('playwright')
const directory = process.env.RESOURCE_SITE_DIR ? path.resolve(process.env.RESOURCE_SITE_DIR) : path.resolve(__dirname, '../../../dist/site')
const html = fs.readFileSync(path.join(directory, 'index.html'), 'utf8')
const origin = new URL(html.match(/rel="canonical" href="([^"]+)"/)[1]).origin
const resource = new URL(origin).hostname.split('.')[0]
const names = { standards: 'Standards', handbook: 'Handbook', anki: 'Anki Deck' }
const article = { standards: '/claims-and-evidence/', handbook: '/verification/', anki: '/cards/verification/' }[resource]
const local = JSON.parse(fs.readFileSync(path.join(directory, 'resources-search/v1.json')))
const remoteIndex = site => JSON.stringify({schema: 1, site, version: 'v2.0.0', count: 1, entries: [
  {id: 'verification', title: 'Verification', path: site === 'anki' ? '/cards/verification/' : '/verification/', text: 'Verification of claims'}
]})

async function check(browserType) {
  const browser = await browserType.launch()
  try {
    const page = await browser.newPage()
    const errors = []
    let failedSite = null
    let failedOnce = false
    let corruptSite = null
    let newerLocalIndex = false
    page.on('pageerror', e => errors.push(e.message))
    const serve = async route => {
      const url = new URL(route.request().url())
      const site = url.hostname.split('.')[0]
      if (url.origin !== origin && url.pathname === '/resources-search/v1.json' && names[site]) {
        if (site === failedSite && !failedOnce) { failedOnce = true; return route.fulfill({status: 503}) }
        if (site === corruptSite) return route.fulfill({status:200, contentType:'application/json', headers:{'access-control-allow-origin':'*'}, body:JSON.stringify({schema:1, site, version:'v2.0.0', count:1, entries:[{id:'bad', title:'Verification', path:'//evil.example/', text:'Verification'}]})})
        return route.fulfill({status: 200, contentType:'application/json', headers:{'access-control-allow-origin':'*'}, body:remoteIndex(site)})
      }
      if (newerLocalIndex && url.origin === origin && url.pathname === '/resources-search/v1.json') {
        return route.fulfill({status: 200, contentType:'application/json', body:remoteIndex(resource)})
      }
      const file = path.join(directory, url.pathname, url.pathname.endsWith('/') ? 'index.html' : '')
      if (url.origin !== origin || !file.startsWith(directory + path.sep) || !fs.existsSync(file)) {
        errors.push(url.href)
        return route.abort()
      }
      return route.fulfill({path: file})
    }
    await page.route('**/*', serve)
    // The rail and mobile menu expose the same article headings. Anchors use
    // either the heading's own ID or the ID of its immediate container.
    async function checkOutline(route) {
      const headings = await page.locator('.doc-content h2').evaluateAll(nodes =>
        nodes.map(node => ({
          text: node.textContent.trim().replace(/\s+/g, ' '),
          id: node.id || node.parentElement.id
        })))
      assert.ok(headings.length > 0, `${resource} ${route} has article headings`)
      assert.ok(headings.every(item => item.id), `${resource} ${route} headings have anchors`)
      for (const selector of ['.doc-outline nav', '.sections nav']) {
        const links = await page.locator(selector + ' a').evaluateAll(nodes =>
          nodes.map(node => ({
            text: node.textContent.trim().replace(/\s+/g, ' '),
            id: decodeURIComponent(node.hash.slice(1))
          })))
        assert.deepEqual(links, headings, `${resource} ${route} ${selector} matches article headings`)
      }
      assert.equal(await page.locator('.doc-outline > b').innerText(), 'On this page')
      assert.equal(await page.locator('.sections > summary').innerText(), 'On this page')
      assert.ok(await page.locator('#copy-link').isVisible(), 'Copy page link is available')
      const actions = page.locator('.doc-outline .page-links a')
      if (resource === 'anki') {
        assert.equal(await actions.count(), 0, 'Anki does not expose its private repository')
      } else {
        assert.equal(await actions.count(), 1)
        assert.equal(await actions.first().innerText(), 'View on GitHub ↗\uFE0E')
        assert.equal(await actions.first().getAttribute('href'), 'https://github.com/hypertrial/' + resource)
      }
      assert.equal(await page.locator('.doc-outline .page-links a', {hasText:'Browse all cards'}).count(), 0)
      const actionBounds = await page.locator('.doc-outline .page-links').evaluate(el => ({
        scrollY,
        height: innerHeight,
        actions: [...el.children].filter(node => !node.hidden).map(node => {
          const rect = node.getBoundingClientRect()
          return {top: rect.top, bottom: rect.bottom, height: rect.height}
        })
      }))
      assert.equal(actionBounds.scrollY, 0, 'Page actions are checked before scrolling')
      assert.equal(actionBounds.actions.length, resource === 'anki' ? 1 : 2)
      assert.ok(actionBounds.actions.every(rect =>
        rect.height > 0 && rect.top >= 0 && rect.bottom <= actionBounds.height),
      `${resource} ${route} page actions fit within a 900px viewport`)
    }
    await page.setViewportSize({width:1280, height:900})
    const routes = resource === 'handbook' ? ['/', '/browse/', article] :
      resource === 'anki' ? ['/', '/cards/', '/cards/data/', article] : ['/', article]
    for (const prefix of ['', '/v1.0.0']) {
      for (const route of routes) {
        await page.goto(origin + prefix + route)
        await checkOutline(prefix + route)
      }
    }
    await page.goto(origin + article)
    await page.evaluate(() => Object.defineProperty(navigator, 'clipboard', {
      configurable: true,
      value: {writeText: text => { window.copiedPageLink = text; return Promise.resolve() }}
    }))
    await page.locator('#copy-link').click()
    assert.equal(await page.evaluate(() => window.copiedPageLink), origin + article)
    assert.equal(await page.locator('#copy-link').innerText(), 'Link copied')

    // When a long outline is scrolled to the current letter, reducing the
    // viewport height must keep that letter visible inside the rail.
    if (resource === 'handbook' || resource === 'anki') {
      const route = resource === 'handbook' ? '/browse/' : '/cards/'
      const target = resource === 'handbook' ? 'group-M' : 'letter-m'
      await page.setViewportSize({width:1280, height:960})
      await page.goto(origin + route)
      await page.evaluate(id => {
        const heading = document.getElementById(id)
        const margin = parseFloat(getComputedStyle(heading).scrollMarginTop)
        scrollTo(0, scrollY + heading.getBoundingClientRect().top - margin + 8)
      }, target)
      await page.waitForFunction(id =>
        document.querySelector('.doc-outline nav a[aria-current]')?.hash === '#' + id, target)
      await page.setViewportSize({width:1280, height:540})
      await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))))
      const position = await page.evaluate(id => {
        const nav = document.querySelector('.doc-outline nav').getBoundingClientRect()
        const active = document.querySelector('.doc-outline nav a[aria-current]')
        const rect = active.getBoundingClientRect()
        return {hash: active.hash, top: rect.top, bottom: rect.bottom,
          navTop: nav.top, navBottom: nav.bottom, height: innerHeight}
      }, target)
      assert.equal(position.hash, '#' + target, 'Resizing preserves the active section')
      assert.ok(position.top >= Math.max(0, position.navTop) - 1 &&
        position.bottom <= Math.min(position.height, position.navBottom) + 1,
      `${resource} active outline section remains visible after resizing`)
    }
    // Readers get the same sidebar structure and navigation behaviour in
    // every resource, including when it moves into the mobile drawer.
    const indexLabels = {standards: 'All standards (12)', handbook: 'All terms (218)', anki: 'All cards (218)'}
    const indexPaths = {standards: '/#browse', handbook: '/browse/', anki: '/cards/'}
    for (const width of [1280, 390]) {
      await page.setViewportSize({width, height: 900})
      for (const prefix of ['', '/v1.0.0']) {
        await page.goto(origin + prefix + '/')
        if (width === 390) await page.locator('#open-menu').click()
        const nav = page.locator('.doc-nav')
        const children = await nav.evaluate(el => [...el.children].map(child => ({
          tag: child.tagName.toLowerCase(),
          text: child.tagName === 'DETAILS' ? child.querySelector('summary').textContent.trim() : child.textContent.trim(),
          href: child.getAttribute('href'),
          open: child.tagName === 'DETAILS' ? child.open : undefined
        })))
        assert.deepEqual(children.slice(0, 4).map(({tag,text,href}) => [tag,text,href]), [
          ['b', 'Getting started', null], ['a', 'Overview', prefix + '/'],
          ['b', 'Browse', null], ['a', indexLabels[resource], prefix + indexPaths[resource]]
        ], `${resource} sidebar opening ${prefix} at ${width}px`)
        const reference = children.findIndex(item => item.tag === 'b' && item.text === 'Reference')
        assert.ok(reference > 4, `${resource} has browse groups ${prefix} at ${width}px`)
        assert.ok(children.slice(4, reference).every(item => item.tag === 'details' && !item.open),
          `${resource} overview browse groups start closed ${prefix} at ${width}px`)
        assert.deepEqual(children.slice(reference).map(({tag,text,href}) => [tag,text,href]), [
          ['b', 'Reference', null], ['a', 'Resources', prefix + '/#reference'],
          ['a', 'Release history', prefix + '/#versions']
        ], `${resource} sidebar reference ${prefix} at ${width}px`)
        assert.equal(await nav.locator('input, button, fieldset').count(), 0,
          `${resource} sidebar contains navigation only`)
        assert.equal(await nav.locator('a[aria-current="page"]').getAttribute('href'), prefix + '/')
        const summary = nav.locator(':scope > details > summary').first()
        await summary.focus()
        await page.keyboard.press('Enter')
        assert.equal(await summary.locator('..').evaluate(el => el.open), true)
        await page.keyboard.press('Enter')
        assert.equal(await summary.locator('..').evaluate(el => el.open), false)
        if (width === 390) await page.locator('#close-menu').click()
        await page.goto(origin + prefix + article)
        if (width === 390) await page.locator('#open-menu').click()
        const selected = nav.locator('details a[aria-current="page"]')
        assert.equal(await selected.count(), 1, `${resource} active detail ${prefix} at ${width}px`)
        assert.equal(await selected.getAttribute('href'), prefix + article)
        await selected.waitFor({state:'visible', timeout:5000})
        assert.ok(await selected.isVisible(), `${resource} active detail is visible`)
        assert.equal(await nav.locator(':scope > details[open]').count(), 1,
          `${resource} opens only the active group`)
        if (width === 390) await page.locator('#close-menu').click()
      }
    }
    if (resource === 'standards') {
      await page.setViewportSize({width:1280, height:900})
      for (const prefix of ['', '/v1.0.0']) {
        await page.goto(origin + prefix + '/')
        const index = page.locator('.doc-nav a[href="' + prefix + '/#browse"]')
        const home = page.locator('.doc-nav a[href="' + prefix + '/"]').first()
        await index.click()
        await page.waitForURL(origin + prefix + '/#browse')
        await page.waitForFunction(link => document.querySelector('.doc-nav a[href="' + link + '"]')?.getAttribute('aria-current') === 'location', prefix + '/#browse')
        assert.equal(await home.getAttribute('aria-current'), null)
        await page.locator('#assurance').evaluate(el => el.scrollIntoView())
        await page.waitForFunction(link => document.querySelector('.doc-nav a[href="' + link + '"]')?.getAttribute('aria-current') === 'location', prefix + '/#browse')
        await page.goBack()
        await page.waitForFunction(link => document.querySelector('.doc-nav a[href="' + link + '"]')?.getAttribute('aria-current') === 'page', prefix + '/')
        await page.goForward()
        await page.waitForFunction(link => document.querySelector('.doc-nav a[href="' + link + '"]')?.getAttribute('aria-current') === 'location', prefix + '/#browse')
        await page.evaluate(() => window.scrollTo(0, 0))
        await page.waitForFunction(link => document.querySelector('.doc-nav a[href="' + link + '"]')?.getAttribute('aria-current') === 'page', prefix + '/')
      }
    }
    // Both editions expose matching overview landmarks and usable outlines.
    await page.setViewportSize({width: 1280, height: 900})
    for (const prefix of ['', '/v1.0.0']) {
      await page.goto(origin + prefix + '/')
      const headings = ['getting-started', 'browse', 'reference', 'versions']
      const introduction = page.locator('.doc-content > h1 + p.lede')
      assert.equal(await introduction.count(), 1, `${resource} overview has a title and introduction`)
      assert.ok((await introduction.innerText()).trim().length > 0)
      assert.equal(await page.locator('#getting-started > h2 + p').count(), 1,
        `${resource} getting started opens with guidance`)
      for (const id of ['browse', 'reference']) {
        assert.ok(await page.locator('#' + id + ' .overview-list a').count() > 0,
          `${resource} ${id} contains a list of links`)
      }
      assert.ok(await page.locator('#versions > p').count() >= 2,
        `${resource} shows versions and attribution`)
      if (resource === 'anki') {
        const download = page.locator('#getting-started a.button[download]')
        assert.equal(await download.count(), 1, 'The primary deck download is in Getting started')
        assert.ok(await download.isVisible())
        assert.equal(await page.locator('#getting-started #import').count(), 0)
        assert.equal(await page.locator('#reference #import').count(), 1,
          'Import instructions and their existing anchor are in Reference')
        assert.ok(await page.locator('#reference').getByRole('heading', {name:'Import into Anki'}).count())
        assert.equal(await page.locator('#reference .overview-list a[href="#import"]').count(), 1)
      } else if (resource === 'handbook') {
        const json = page.locator('#reference .overview-list a[href="/v1.0.0/terms.json"]')
        assert.equal(await json.count(), 1)
        assert.notEqual(await json.getAttribute('download'), null, 'The glossary data link downloads the JSON file')
      } else {
        assert.equal(await page.locator('#reference .overview-list a[href="/v1.0.0/standards.json"]').count(), 1,
          'The machine-readable index appears in the Reference list')
      }
      const font = locator => locator.evaluate(node => {
        const style = getComputedStyle(node)
        return [style.fontFamily, style.fontSize, style.fontWeight, style.lineHeight]
      })
      const titleStyle = await font(page.locator('.doc-content > h1'))
      const sectionStyle = await font(page.locator('#getting-started > h2'))
      assert.deepEqual(await page.locator('.doc-content h2').evaluateAll(nodes => nodes.map(node =>
        node.id || node.closest('section[id]')?.id || '')), headings,
      `${resource} overview sections ${prefix}`)
      const outline = page.locator('.doc-outline nav[aria-label="On this page"] a')
      assert.deepEqual(await outline.evaluateAll(nodes => nodes.map(node => node.getAttribute('href'))),
        headings.map(id => '#' + id), `${resource} overview outline ${prefix}`)
      for (const id of headings) {
        assert.ok(await page.locator('.doc-content #' + id).count(), `${resource} missing ${id}`)
      }
      await page.goto(origin + prefix + article)
      assert.equal(await page.locator('.doc-content > h1 + p.doc-meta + p.lede').count(), 1,
        `${resource} detail title, metadata and introduction have the shared order`)
      assert.deepEqual(await font(page.locator('.doc-content > h1')), titleStyle,
        `${resource} detail and overview titles share typography`)
      const pager = page.locator('.doc-content > nav.pager')
      assert.equal(await pager.count(), 1, `${resource} detail has previous and next navigation`)
      const pagerLinks = await pager.locator('a').evaluateAll(nodes =>
        nodes.map(node => ({href: node.href, text: node.textContent.trim()})))
      assert.equal(pagerLinks.length, 2, `${resource} middle detail has both adjacent links`)
      assert.ok(pagerLinks.every(link => link.text && new URL(link.href).origin === origin &&
        (!prefix || new URL(link.href).pathname.startsWith(prefix + '/'))),
      `${resource} adjacent links stay within the selected edition`)
      if (resource !== 'standards') {
        const example = page.locator('.doc-content h2#example')
        assert.equal(await example.count(), 1)
        assert.equal(await page.locator('.doc-content h2#example + .example').count(), 1,
          `${resource} example follows its heading`)
        assert.deepEqual(await font(example), sectionStyle, `${resource} example heading uses shared typography`)
        const expectedLink = resource === 'anki' ? 'View in Handbook' : 'Preview in Anki'
        const related = page.locator('.doc-content #related-resources')
        if (resource === 'anki' || await page.getByRole('link', {name:expectedLink}).count()) {
          assert.equal(await related.count(), 1, `${resource} groups related resources`)
          const section = related.locator('..')
          assert.ok(await section.evaluate(node => node.nextElementSibling?.matches('nav.pager')),
            `${resource} related resources immediately precede the pager`)
          assert.equal(await section.getByRole('link', {name:expectedLink}).count(), 1)
        }
      }
      if (resource === 'handbook' || resource === 'anki') {
        const browseRoutes = resource === 'handbook' ? ['/browse/'] : ['/cards/', '/cards/data/']
        for (const route of browseRoutes) {
          await page.goto(origin + prefix + route)
          assert.equal(await page.locator('.doc-content > h1 + p.lede').count(), 1,
            `${resource} ${route} has a title and introduction`)
          assert.equal(await page.locator('.doc-content h2#browse-letters').count(), 1)
          const letters = page.locator('.doc-content nav.letters a')
          assert.ok(await letters.count() > 0, `${resource} ${route} has letter navigation`)
          assert.ok(await letters.evaluateAll(nodes => nodes.every(node =>
            node.hash && document.getElementById(decodeURIComponent(node.hash.slice(1))))),
          `${resource} ${route} letter links target groups`)
          const lists = page.locator('.doc-content section .index-list')
          assert.ok(await lists.count() > 0)
          assert.ok(await lists.evaluateAll(nodes => nodes.every(node => getComputedStyle(node).display === 'grid')),
            `${resource} ${route} entries use the shared grid`)
          assert.ok(await page.getByText(resource === 'handbook' ? 'Filter by family' : 'Choose a family', {exact:true}).count())
          if (route === '/cards/data/') {
            assert.ok(await page.locator('.browse-list .item-family').count() > 0,
              'Filtered card rows retain their family label')
          }
        }
      }
    }
    for (const width of [320, 390, 680, 768, 900, 1280]) {
      await page.setViewportSize({width, height: 900})
      for (const route of ['/', article]) {
        await page.goto(origin + route)
        await page.evaluate(() => document.fonts.ready)
        assert.deepEqual(await page.locator('header nav > a, header nav summary').allInnerTexts(), ['Research Labs', 'Resources', 'GitHub'])
        assert.deepEqual(await page.locator('.doc-band a').allInnerTexts(), ['Standards', 'Handbook', 'Anki Deck'])
        assert.equal(await page.locator('.doc-band a[aria-current=page]').innerText(), names[resource])
        assert.equal(await page.locator('h1').count(), 1)
        if (width === 900) {
          const articleBox = await page.locator('.doc-content').boundingBox()
          const navBox = await page.locator('.doc-side').boundingBox()
          assert.ok(navBox && articleBox.x > navBox.x && articleBox.width > width / 2,
            'Tablet layout must keep the reading column beside the visible sidebar')
          assert.ok(await page.locator('#open-menu').isHidden())
          assert.ok(await page.locator('.doc-side [data-search]').isVisible())
        }
        assert.equal(await page.locator('.lab-hero').count(), 0)
        assert.deepEqual(await page.locator('footer a').allTextContents(), ['GitHub', 'LinkedIn', 'X', 'Contact', 'Privacy', 'Terms'])
        for (const size of [100, 200]) {
          const fits = await page.evaluate(percent => {
            document.documentElement.style.fontSize = percent + '%'
            return document.documentElement.scrollWidth <= innerWidth
          }, size)
          assert.ok(fits, `${resource} ${route} overflows at ${width}px and ${size}% text`)
        }
        if (width === 900) {
          await page.locator('#open-menu').click()
          await page.locator('#drawer .doc-nav').waitFor()
          await page.locator('#close-menu').click()
        }
        await page.evaluate(() => { document.documentElement.style.fontSize = '' })
        if (width === 900) await page.locator('.doc-grid > .doc-side').waitFor()
        if (browserType === chromium && [320, 1280].includes(width)) {
          await page.addScriptTag({path: require.resolve('axe-core/axe.min.js')})
          const violations = await page.evaluate(async () => (await axe.run(document, {runOnly: {type:'tag', values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})).violations.filter(v => ['serious','critical'].includes(v.impact)).map(v => [v.id, v.nodes[0].target]))
          assert.deepEqual(violations, [], `${resource} ${route} axe ${width}px`)
        }
      }
    }
    await page.setViewportSize({width: 1280, height: 900})
    await page.goto(origin + article)
    await page.locator('.ht-skip').focus()
    await page.keyboard.press('Enter')
    assert.equal(await page.evaluate(() => document.activeElement.id), 'main')
    const research = page.locator('header summary').first()
    await research.focus()
    await page.keyboard.press('Enter')
    assert.ok(await page.getByRole('link', {name: 'TitanSkies'}).isVisible())
    await page.keyboard.press('Escape')
    assert.ok(await research.evaluate(el => el === document.activeElement))
    await page.keyboard.press('/')
    assert.ok(await page.getByRole('dialog', {name: 'Search resources'}).isVisible())
    assert.equal(await page.evaluate(() => document.activeElement.id), 'doc-query')
    await page.fill('#doc-query', 'verification')
    await page.locator('#doc-results a').first().waitFor()
    assert.ok((await page.locator('#doc-results').innerText()).toLowerCase().includes('verification'))
    await page.keyboard.press('ArrowDown')
    assert.ok(await page.locator('#doc-results a:focus').count())
    await page.keyboard.press('Escape')
    assert.equal(await page.locator('#doc-search[open]').count(), 0)
    await page.keyboard.press('Control+k')
    assert.ok(await page.locator('#doc-search').isVisible())
    await page.fill('#doc-query', 'zz_no_matches_0391')
    await page.getByText('No matches. Try another term.').waitFor()
    await page.keyboard.press('Enter')
    assert.ok(await page.locator('#doc-search').isVisible(), 'An empty search must stay open')
    await page.keyboard.press('Escape')

    assert.equal(await page.locator('#doc-search[open]').count(), 0, 'Escape closes search even with text in the query')

    // A remote index failure must not hide successful local results; retry restores it.
    await page.reload()
    failedSite = Object.keys(names).find(site => site !== resource)
    failedOnce = false
    await page.keyboard.press('/')
    await page.fill('#doc-query', 'verification')
    await page.locator('#doc-results a').first().waitFor()
    await page.getByRole('button', {name:'All Resources · Latest'}).click()
    await page.getByText(`Unavailable: ${names[failedSite]}.`, {exact:false}).waitFor()
    assert.ok(await page.locator('#doc-results a').count())
    await page.locator('#retry-search').click()
    await page.locator('#doc-results h2').filter({hasText:names[failedSite]}).waitFor()
    assert.ok(!(await page.locator('#doc-status').innerText()).includes('Unavailable'))
    await page.keyboard.press('Escape')

    // Search rejects remote entries that try to send a reader to another origin.
    await page.reload()
    corruptSite = Object.keys(names).find(site => site !== resource)
    await page.keyboard.press('/')
    await page.fill('#doc-query', 'verification')
    await page.locator('#doc-results a').first().waitFor()
    await page.getByRole('button', {name:'All Resources · Latest'}).click()
    await page.getByText(`Unavailable: ${names[corruptSite]}.`, {exact:false}).waitFor()
    assert.equal(await page.locator('#doc-results a[href^="https://evil.example"]').count(), 0)
    corruptSite = null
    await page.locator('#retry-search').click()
    await page.locator('#doc-results h2').filter({hasText:names[Object.keys(names).find(site => site !== resource)]}).waitFor()
    await page.keyboard.press('Escape')

    // An open page can see a newer release in All Resources before local search.
    await page.goto(origin + '/')
    newerLocalIndex = true
    await page.keyboard.press('/')
    await page.getByRole('button', {name:'All Resources · Latest'}).click()
    await page.fill('#doc-query', 'verification')
    await page.locator('#doc-results h2').filter({hasText:names[resource] + ' v2.0.0'}).waitFor()
    await page.locator('.scopes button').first().click()
    await page.locator('#retry-search').waitFor()
    newerLocalIndex = false
    await page.locator('#retry-search').click()
    await page.locator('#doc-results h2').filter({hasText:names[resource] + ' ' + local.version}).waitFor()
    await page.keyboard.press('Escape')

    // Versioned local search keeps paths within the viewed release.
    await page.goto(origin + '/v1.0.0/' + article.slice(1))
    await page.keyboard.press('/')
    await page.fill('#doc-query', 'verification')
    await page.locator('#doc-results a').first().waitFor()
    const hrefs = await page.locator('#doc-results a').evaluateAll(nodes => nodes.map(a => a.pathname))
    assert.ok(hrefs.every(href => href.startsWith('/v1.0.0/')))
    await page.keyboard.press('Escape')

    await page.setViewportSize({width:390, height:844})
    await page.goto(origin + article)
    await page.getByRole('button', {name:'☰ Menu'}).click()
    assert.ok(await page.locator('#drawer').isVisible())
    assert.ok(await page.locator('#drawer .editions summary').isVisible())
    if (resource === 'handbook') {
      const current = page.locator('#drawer .doc-nav [aria-current="page"]')
      assert.ok(await current.isVisible(), 'Current Handbook term must be visible when the menu opens')
      const positions = await page.evaluate(() => {
        const current = document.querySelector('#drawer .doc-nav [aria-current="page"]').getBoundingClientRect()
        const drawer = document.querySelector('#drawer').getBoundingClientRect()
        const close = document.querySelector('#close-menu').getBoundingClientRect()
        return {current: {top: current.top, bottom: current.bottom}, drawer: {top: drawer.top, bottom: drawer.bottom}, close: {top: close.top, bottom: close.bottom}}
      })
      assert.ok(positions.current.top >= positions.drawer.top && positions.current.bottom <= positions.drawer.bottom,
        'Opening the Handbook menu must reveal the current term within the drawer')
      assert.ok(positions.close.top >= positions.drawer.top && positions.close.bottom <= positions.drawer.bottom,
        'Opening the Handbook menu must keep Close within the drawer')
    }
    await page.keyboard.press('Escape')
    assert.equal(await page.locator('#drawer[open]').count(), 0)
    assert.equal(await page.evaluate(() => document.activeElement.id), 'open-menu')
    const mobileSearch = page.locator('.doc-tools [data-search]')
    await mobileSearch.click()
    assert.ok(await page.locator('#doc-search').isVisible())
    await page.keyboard.press('Escape')
    assert.ok(await mobileSearch.evaluate(el => el === document.activeElement))

    // Every overview exposes its outline on mobile, and its links reach the
    // corresponding section without moving the toolbar controls.
    await page.goto(origin + '/')
    const overviewOutline = page.locator('.sections')
    const menuBeforeOutline = await page.locator('#open-menu').boundingBox()
    await overviewOutline.locator('summary').click()
    assert.ok(await overviewOutline.evaluate(el => el.open), `${resource} mobile outline opens`)
    const menuAfterOutline = await page.locator('#open-menu').boundingBox()
    assert.ok(Math.abs(menuBeforeOutline.y - menuAfterOutline.y) < 2)
    await overviewOutline.locator('a[href="#browse"]').click()
    await page.waitForURL(origin + '/#browse')
    await page.locator('#browse:focus').waitFor()
    assert.equal(await overviewOutline.evaluate(el => el.open), false)
    await page.waitForFunction(() =>
      document.querySelector('.sections nav a[aria-current]')?.getAttribute('href') === '#browse')
    await page.goto(origin + article)

    if (resource === 'standards') {
      const outline = page.locator('.sections')
      const summary = outline.locator('summary')
      const menu = page.getByRole('button', {name:'☰ Menu'})
      const menuBefore = await menu.boundingBox()
      const searchBefore = await mobileSearch.boundingBox()
      await summary.click()
      assert.ok(await outline.evaluate(el => el.open), 'Outline should open')
      const menuAfter = await menu.boundingBox()
      const searchAfter = await mobileSearch.boundingBox()
      assert.ok(Math.abs(menuBefore.y - menuAfter.y) < 2 && Math.abs(searchBefore.y - searchAfter.y) < 2,
        'Opening the mobile outline must not move Menu or Search')
      await page.keyboard.press('Escape')
      assert.equal(await outline.evaluate(el => el.open), false, 'Escape should close the outline')
      assert.ok(await summary.evaluate(el => el === document.activeElement), 'Escape should restore focus to the outline')
      await summary.click()
      await outline.locator('a[href="#acceptance-checks"]').click()
      await page.waitForURL(origin + article + '#acceptance-checks')
      await page.locator('#acceptance-checks:focus').waitFor()
      assert.equal(await outline.evaluate(el => el.open), false)
      await page.goto(origin + article)
    }

    // Long result sets must leave the search controls available while results scroll.
    await mobileSearch.click()
    await page.fill('#doc-query', 'a')
    await page.locator('#doc-results a').first().waitFor()
    const showAll = page.locator('#doc-results button').first()
    if (await showAll.isVisible()) await showAll.click()
    await page.locator('#doc-results a').last().focus()
    for (const selector of ['#doc-query', '#doc-search button[aria-label="Close search"]']) {
      const box = await page.locator(selector).boundingBox()
      assert.ok(box && box.y >= 0 && box.y + box.height <= 844,
        `${selector} must stay in the viewport when results are scrolled`)
    }
    await page.keyboard.press('Escape')

    if (resource === 'handbook') {
      await page.setViewportSize({width:1280, height:900})
      await page.goto(origin + '/')
      assert.equal(await page.locator('[data-index-term]').count(), 0,
        'Overview should offer a concise introduction to the separate glossary')
      await page.goto(origin + '/browse/')
      assert.equal(await page.locator('[data-index-term]').count(), 218)
      async function checkVisibleLetters() {
        await page.waitForFunction(() => {
          const groups = [...document.querySelectorAll('[data-index-group]')]
          return ['.doc-outline nav', '.sections nav'].every(selector =>
            groups.every(group => {
              const link = document.querySelector(selector + ' a[href="#' + group.id + '"]')
              return link && link.hidden === group.hidden
            }))
        })
        const result = await page.evaluate(() => {
          const expected = [...document.querySelectorAll('[data-index-group]:not([hidden])')].map(node => '#' + node.id)
          const links = selector => [...document.querySelectorAll(selector + ' a:not([hidden])')].map(node => node.getAttribute('href'))
          const active = [...document.querySelectorAll('.doc-outline a[aria-current], .sections a[aria-current]')]
          return {expected: ['#browse-letters', ...expected], desktop: links('.doc-outline nav'),
            mobile: links('.sections nav'), activeHidden: active.some(node => node.hidden)}
        })
        assert.deepEqual(result.desktop, result.expected)
        assert.deepEqual(result.mobile, result.expected)
        assert.equal(result.activeHidden, false, 'Hidden outline entries must not remain active')
      }
      await checkVisibleLetters()
      await page.locator('.doc-outline a[href="#group-K"]').click()
      await page.waitForFunction(() =>
        document.querySelector('.doc-outline nav a[aria-current]')?.getAttribute('href') === '#group-K')
      await page.locator('[data-family-filter=standards]').uncheck()
      await checkVisibleLetters()
      assert.equal(await page.locator('.doc-outline a[href="#group-K"]').getAttribute('aria-current'), null,
        'Filtering out an active letter clears its active state')
      await page.locator('.handbook-overview-reset').click()
      const initial = await page.locator('[data-index-term]:visible').count()
      const navLinks = await page.locator('.doc-nav [data-term-link]').count()
      await page.locator('[data-family-filter=assurance]').uncheck()
      assert.ok(await page.locator('[data-index-term]:visible').count() < initial)
      assert.equal(await page.locator('[data-index-term]:visible').count(),
        await page.locator('[data-index-term]:visible .item-family:visible').count(),
        'Filtered glossary rows retain their family labels')
      assert.equal(await page.locator('.doc-nav [data-term-link]').count(), navLinks)
      assert.equal(await page.locator('.doc-nav [data-term-link][hidden]').count(), 0,
        'Filtering the glossary must not hide sidebar links')
      await checkVisibleLetters()
      await page.locator('.handbook-overview-reset').click()
      assert.equal(await page.locator('[data-index-term]:visible').count(), initial)
      await checkVisibleLetters()
      for (const filter of await page.locator('[data-family-filter]').all()) await filter.uncheck()
      assert.equal(await page.locator('[data-index-term]:visible').count(), 0)
      assert.ok(await page.locator('.handbook-overview-empty').isVisible())
      await checkVisibleLetters()
      await page.locator('.handbook-overview-reset').click()
      assert.equal(await page.locator('[data-index-term]:visible').count(), initial)
      await checkVisibleLetters()
      await page.setViewportSize({width:390, height:844})
      await page.locator('.sections summary').focus()
      await page.keyboard.press('Enter')
      assert.ok(await page.locator('.sections').evaluate(node => node.open))
      await page.locator('.sections a[href="#group-A"]').click()
      await page.waitForURL(origin + '/browse/#group-A')
      assert.equal(await page.locator('.sections').evaluate(node => node.open), false)
      await page.setViewportSize({width:1280, height:900})
      await page.goto(origin + '/v1.0.0/browse/')
      assert.equal(await page.locator('[data-index-term]').count(), 218)
      assert.equal(await page.locator('#verification').getAttribute('href'), '/v1.0.0/verification/')
      await page.goto(origin + '/v1.0.0/#verification')
      await page.waitForURL(origin + '/v1.0.0/verification/')
    }
    if (resource === 'handbook' || resource === 'anki') {
      // The active entry is expanded, visible, and stays within the selected
      // edition when the reader uses the alphabetical navigation.
      for (const prefix of ['', '/v1.0.0']) {
        const route = prefix + article
        await page.setViewportSize({width:1280, height:900})
        await page.goto(origin + route)
        const current = page.locator('.doc-nav [data-letter-group] a[aria-current="page"]')
        assert.equal(await current.count(), 1, `${resource} active alphabet entry ${prefix}`)
        assert.equal(await current.getAttribute('href'), route)
        await current.waitFor({state:'visible', timeout:5000})
        assert.ok(await current.isVisible(), `${resource} active alphabet entry is expanded`)
        const group = page.locator('.doc-nav [data-letter-group]').filter({
          has: page.locator('a[aria-current="page"]')
        })
        assert.equal(await group.locator('summary').innerText(), 'V')
        const first = page.locator('.doc-nav [data-letter-group]').first()
        assert.equal(await first.locator('summary').innerText(), 'A')
        if (!await first.evaluate(node => node.open)) await first.locator('summary').click()
        const link = first.locator('a').first()
        const href = await link.getAttribute('href')
        assert.ok(href.startsWith(prefix + '/'), `${resource} letter entry stays in edition`)
        await link.click()
        await page.waitForURL(origin + href)
        assert.equal(await page.locator('.doc-content h1').count(), 1)
      }
      // The same term has the same display name in detail, navigation and search.
      for (const prefix of ['', '/v1.0.0']) {
        const target = prefix + (resource === 'handbook' ? '/acceptance-test/' : '/cards/acceptance-test/')
        await page.goto(origin + target)
        assert.equal(await page.locator('.doc-content h1').innerText(), 'Acceptance Test')
        assert.equal(await page.locator('.doc-nav a[aria-current="page"]').innerText(), 'Acceptance Test')
        await page.keyboard.press('/')
        await page.fill('#doc-query', 'acceptance test')
        const result = page.locator('#doc-results a[href$="' + target + '"]')
        await result.waitFor()
        assert.ok((await result.innerText()).includes('Acceptance Test'))
        await page.keyboard.press('Escape')
      }
    }
    if (resource === 'anki') {
      await page.goto(origin + article)
      const card = page.locator('.anki-card')
      assert.equal(await card.getAttribute('open'), null)
      assert.deepEqual(await page.locator('.doc-outline nav a').evaluateAll(nodes => nodes.map(a => a.hash)),
        ['#answer', '#example', '#related-resources'])
      assert.equal(await page.locator('.doc-outline [aria-current][href="#answer"], .doc-outline [aria-current][href="#example"]').count(), 0,
        'A closed card must not mark hidden answer sections as active')
      await page.locator('.doc-outline [href="#related-resources"]').click()
      await page.waitForFunction(() => document.querySelector('.doc-outline [aria-current]')?.hash === '#related-resources')
      assert.equal(await card.getAttribute('open'), null, 'Related resources does not reveal the answer')
      await page.locator('.doc-outline [href="#answer"]').click()
      await card.locator('.anki-answer').waitFor({state:'visible', timeout:3000})
      await card.locator('summary').click()
      assert.equal(await card.getAttribute('open'), null)
      await page.locator('.doc-outline [href="#example"]').click()
      await card.locator('#example').waitFor({state:'visible', timeout:3000})
      await page.goto(origin + '/v1.0.0' + article + '#example')
      await card.locator('#example').waitFor({state:'visible', timeout:3000})
      assert.equal(await page.locator('a[download]').count(), 0)
      await page.setViewportSize({width:390, height:844})
      await page.goto(origin + article)
      await page.locator('.sections summary').click()
      await page.locator('.sections [href="#example"]').click()
      await card.locator('#example').waitFor({state:'visible', timeout:3000})
      assert.equal(await page.locator('.sections').evaluate(node => node.open), false)
      await page.setViewportSize({width:1280, height:900})
      await page.goto(origin + '/')
      const downloads = await page.locator('a[download]').evaluateAll(links => links.map(a => a.href))
      assert.equal(downloads.length, 2)
      assert.equal(downloads[0], downloads[1])
      await page.goto(origin + '/cards/deduplication/')
      await page.locator('.anki-card summary').click()
      const code = page.locator('.anki-answer pre').first()
      assert.ok(await code.evaluate(el => el.scrollWidth <= el.clientWidth), 'Long code must wrap')
    }
    if (resource === 'standards') {
      await page.goto(origin + '/')
      await page.locator('#open-menu').click()
      await page.locator('#drawer a[href="/#reference"]').click()
      await page.waitForURL(origin + '/#reference')
      // macOS WebKit uses Option-Tab to include hyperlinks in keyboard traversal.
      const nextControl = browserType === webkit && process.platform === 'darwin' ? 'Alt+Tab' : 'Tab'
      await page.locator('#reference:focus').waitFor()
      await page.keyboard.press(nextControl)
      assert.ok(await page.locator('#reference a:focus').count(), 'Tab should continue in the selected section')
      await page.goto(origin + article)
      await mobileSearch.click()
      await page.fill('#doc-query', 'acceptance checks')
      await page.locator('#doc-results a[href$="/claims-and-evidence/#acceptance-checks"]').click()
      await page.waitForURL(origin + article + '#acceptance-checks')
      await page.locator('#acceptance-checks:focus').waitFor()
      for (const selector of ['.doc-content .pager a[href="/terminology/"]',
        '.doc-content .pager a[href="/evidence-records/"]', '#copy-link']) {
        await page.keyboard.press(nextControl)
        assert.ok(await page.locator(selector + ':focus').count(),
          `Tab should reach ${selector} after the selected search result`)
      }
      await page.goto(origin + '/make/')
      assert.ok(await page.locator('.std-table-scroll').count() > 0)
      for (const width of [320, 1280]) {
        await page.setViewportSize({width, height:900})
        await page.waitForTimeout(80)
        const tables = await page.locator('.std-table-scroll').evaluateAll(nodes => nodes.map(node => ({
          overflow: node.scrollWidth > node.clientWidth,
          hint: !node.previousElementSibling.hidden
        })))
        assert.ok(tables.every(table => table.overflow === table.hint), `table hint at ${width}px`)
        if (width === 320) {
          assert.ok(tables.every(table => !table.overflow), 'Two-column tables fit a narrow page')
        }
      }
      // Wider tables still scroll, and say so.
      await page.goto(origin + '/terminology/')
      await page.setViewportSize({width:320, height:900})
      await page.waitForTimeout(80)
      assert.ok(await page.locator('.std-table-scroll').evaluateAll(nodes => nodes.some(node =>
        node.querySelector('tr').children.length > 2 && node.scrollWidth > node.clientWidth &&
        node.previousElementSibling.getClientRects().length > 0)), 'A wide table shows its scroll hint')
      await page.setViewportSize({width:1280, height:900})
      await page.goto(origin + '/make/')
      // Excerpts read as text, without table, list or byline markup.
      await page.locator('.doc-side [data-search]').click()
      await page.fill('#doc-query', 'lint')
      await page.locator('#doc-results a small').first().waitFor()
      for (const excerpt of await page.locator('#doc-results a small').allInnerTexts()) {
        assert.doesNotMatch(excerpt, /\||Hypertrial Standards · v| - /)
      }
      await page.locator('#doc-results a[href$="/make/#commands"]').click()
      await page.locator('#commands:focus').waitFor()
      assert.equal(await page.locator('#commands').evaluate(el => getComputedStyle(el).outlineStyle), 'none',
        'A fragment heading takes focus without a box')
    }
    // Opening the sidebar at short heights must keep its close control reachable.
    await page.setViewportSize({width: 320, height: 460})
    await page.goto(origin + article)
    await page.getByRole('button', {name:'☰ Menu'}).click()
    assert.ok(await page.getByRole('button', {name:'Close ×'}).isVisible())
    await page.getByRole('button', {name:'Close ×'}).click()
    if (browserType === chromium) {
      await page.emulateMedia({forcedColors:'active'})
      await page.keyboard.press('Tab')
      await page.getByRole('button', {name:'☰ Menu'}).focus()
      assert.ok(await page.getByRole('button', {name:'☰ Menu'}).evaluate(el => {
        const style = getComputedStyle(el)
        return style.outlineStyle !== 'none' && parseFloat(style.outlineWidth) > 0
      }), 'keyboard focus must remain visible in forced colours')
      await page.emulateMedia({forcedColors:'none'})
    }
    const touch = await browser.newPage({hasTouch:true, isMobile:true, viewport:{width:390, height:844}})
    await touch.route('**/*', serve)
    await touch.goto(origin + article)
    await touch.locator('header .resources-menu summary').tap()
    assert.equal(await touch.locator('header .resources-menu').evaluate(el => el.open), true)
    assert.deepEqual(await touch.locator('header .resources-menu a').allTextContents(), ['Standards', 'Handbook', 'Anki'])
    await touch.locator('header .resources-menu summary').tap()
    assert.equal(await touch.locator('header .resources-menu').evaluate(el => el.open), false)
    await touch.getByRole('button', {name:'☰ Menu'}).tap()
    assert.ok(await touch.locator('#drawer').isVisible())
    await touch.getByRole('button', {name:'Close ×'}).tap()
    assert.equal(await touch.locator('#drawer[open]').count(), 0)
    // The dialog follows the visible area when an on-screen keyboard covers the page.
    await touch.goto(origin + article)
    await touch.locator('.doc-tools [data-search]').tap()
    await touch.fill('#doc-query', 'a')
    await touch.locator('#doc-results a').nth(1).waitFor()
    for (const [width, height, visible] of [[390, 844, 420], [844, 390, 190]]) {
      await touch.setViewportSize({width, height})
      await touch.evaluate(value => {
        Object.defineProperty(visualViewport, 'height', {configurable: true, get: () => value})
        visualViewport.dispatchEvent(new Event('resize'))
      }, visible)
      const bottoms = await touch.locator('#doc-status, #doc-results a').evaluateAll(nodes =>
        nodes.slice(0, 3).map(node => node.getBoundingClientRect().bottom))
      assert.ok(bottoms.every(bottom => bottom <= visible),
        `${resource} status and two results stay above the keyboard at ${width}x${height}: ${bottoms}`)
    }
    await touch.setViewportSize({width:320, height:700})
    await touch.fill('#doc-query', 'the')
    await touch.evaluate(() => {
      Object.defineProperty(visualViewport, 'height', {configurable: true, get: () => 340})
      visualViewport.dispatchEvent(new Event('resize'))
    })
    await touch.locator('#doc-results mark').first().waitFor({state:'attached'})
    assert.ok(await touch.locator('#doc-results small mark').evaluateAll(marks => marks.every(mark =>
      mark.getBoundingClientRect().right <= mark.parentElement.getBoundingClientRect().right)),
    `${resource} highlighted matches are not cut off`)
    await touch.evaluate(() => { delete visualViewport.height })
    await touch.setViewportSize({width:390, height:844})
    await touch.keyboard.press('Escape')

    // Short links take taps across at least 44px, although their text is smaller.
    const reaches = (locator, dx, dy) => locator.evaluate((el, [x, y]) => {
      el.scrollIntoView({block:'center', behavior:'instant'})
      const box = el.getBoundingClientRect()
      return document.elementFromPoint(box.x + box.width / 2 + x, box.y + box.height / 2 + y) === el
    }, [dx, dy])
    await touch.goto(origin + article)
    for (const selector of ['.doc-meta a', '.pager a']) {
      const link = touch.locator(selector).first()
      for (const dy of [-21, -10, 10, 21]) assert.ok(await reaches(link, 0, dy), `${resource} ${selector} touch height at ${dy}`)
    }
    for (const dx of [-20, 23.5]) {
      assert.ok(await reaches(touch.locator('.ht-footer a', {hasText:/^X$/}), dx, 0), `${resource} footer touch width`)
    }
    // At 200% text, links wrap but each still takes taps on its own words.
    await touch.goto(origin + article)
    const covered = await touch.evaluate(() => {
      document.documentElement.style.fontSize = '200%'
      return [...document.querySelectorAll('.doc-meta a, .pager a, .ht-footer a')].filter(link => {
        link.scrollIntoView({block:'center', behavior:'instant'})
        const words = document.createRange()
        words.selectNodeContents(link)
        return [...words.getClientRects()].some(box => [2, box.height / 2, box.height - 2].some(y =>
          [1, box.width / 2, box.width - 1].some(x =>
            !link.contains(document.elementFromPoint(box.x + x, box.y + y)))))
      }).map(link => link.textContent.trim())
    })
    assert.deepEqual(covered, [], `${resource} hit areas do not cover other links`)
    if (resource === 'standards') {
      await touch.goto(origin + '/make/')
      assert.ok(await touch.evaluate(() => {
        document.documentElement.style.fontSize = '200%'
        return [...document.querySelectorAll('.std-table-scroll')].every(
          table => table.scrollWidth <= table.clientWidth)
      }), 'Two-column tables fit at 200% text')
    }
    // Resource tab labels wrap between tabs, never inside a word.
    await touch.setViewportSize({width:375, height:812})
    assert.ok(await touch.evaluate(() => {
      document.documentElement.style.fontSize = '200%'
      return [...document.querySelectorAll('.doc-band a')].every(link => {
        const range = document.createRange()
        range.selectNodeContents(link.lastChild)
        return range.getClientRects().length === 1
      }) && document.documentElement.scrollWidth <= innerWidth
    }), `${resource} resource tabs keep whole words`)
    // A short landscape screen still shows the whole outline panel.
    await touch.setViewportSize({width:844, height:340})
    await touch.goto(origin + article)
    await touch.locator('.sections summary').tap()
    await touch.waitForFunction(() =>
      document.querySelector('.sections nav').getBoundingClientRect().bottom <= innerHeight + 1)
    // With an unpinned header the panel still fits on a very short screen.
    await touch.setViewportSize({width:320, height:256})
    await touch.goto(origin + article)
    await touch.locator('.sections summary').tap()
    await touch.waitForFunction(() =>
      document.querySelector('.sections nav').getBoundingClientRect().bottom <= innerHeight + 1)
    // Touch screens wide enough for the sidebar get full-height rows.
    await touch.setViewportSize({width:820, height:1180})
    await touch.goto(origin + article)
    await touch.locator('.doc-side .editions summary').tap()
    const rows = await touch.locator('.doc-side .doc-nav :is(a,summary), .editions :is(a,summary), .doc-side [data-search], .page-links > *').evaluateAll(nodes =>
      nodes.filter(node => node.getClientRects().length).map(node => node.getBoundingClientRect().height))
    assert.ok(rows.length > 3 && rows.every(height => height >= 43.5), `${resource} touch sidebar rows`)
    // Wider touch screens also show the outline rail.
    await touch.setViewportSize({width:1180, height:820})
    await touch.goto(origin + article)
    for (const selector of ['.doc-outline nav a', '.page-links > *']) {
      const heights = await touch.locator(selector).evaluateAll(nodes =>
        nodes.filter(node => node.getClientRects().length).map(node => node.getBoundingClientRect().height))
      assert.ok(heights.length > 0 && heights.every(height => height >= 43.5), `${resource} touch ${selector} rows`)
    }
    // A sidebar taller than the article must not push the title down the page.
    for (const [width, height] of [[956, 330], [1032, 1376]]) {
      await touch.setViewportSize({width, height})
      await touch.goto(origin + article)
      const layout = await touch.evaluate(() => {
        const title = document.querySelector('.doc-content h1')
        document.querySelector('.doc-content').replaceChildren(title)
        const box = selector => document.querySelector(selector).getBoundingClientRect()
        return {gap: title.getBoundingClientRect().top - box('.doc-tools').bottom,
          links: box('.doc-outline').top - box('.doc-content').bottom,
          side: box('.doc-side').bottom, footer: box('.ht-footer').top}
      })
      assert.ok(layout.gap < 48, `${resource} title follows the toolbar at ${width}x${height}: ${layout.gap}`)
      assert.ok(layout.links < 48, `${resource} page links follow the article at ${width}x${height}: ${layout.links}`)
      assert.ok(layout.side <= layout.footer + 1, `${resource} sidebar stays above the footer`)
    }
    await touch.close()
    const fallback = await browser.newPage({javaScriptEnabled:false})
    await fallback.route('**/*', serve)
    await fallback.goto(origin + (resource === 'handbook' ? '/v1.0.0/#verification' : article))
    assert.equal(await fallback.locator('#doc-search[open]').count(), 0)
    if (resource === 'handbook') {
      const term = fallback.locator('#verification')
      assert.ok(await term.count())
      assert.equal(await term.getAttribute('href'), '/v1.0.0/verification/')
      await fallback.goto(origin + '/browse/')
      assert.equal(await fallback.locator('[data-index-term]').count(), 218)
      assert.equal(await fallback.locator('#verification').getAttribute('href'), '/verification/')
      await fallback.goto(origin + '/v1.0.0/browse/#verification')
      assert.equal(await fallback.locator('#verification').getAttribute('href'), '/v1.0.0/verification/')
    }
    if (resource === 'anki') {
      await fallback.locator('.doc-outline [href="#answer"]').click()
      await fallback.locator('.anki-answer').waitFor({state:'visible', timeout:3000})
      await fallback.locator('.anki-card summary').click()
      assert.ok(await fallback.locator('.anki-answer').isHidden())
      await fallback.locator('.doc-outline [href="#example"]').click()
      await fallback.locator('#example').waitFor({state:'visible', timeout:3000})
      await fallback.goto(origin + '/v1.0.0' + article + '#example')
      await fallback.locator('#example').waitFor({state:'visible', timeout:3000})
    }
    assert.ok(await fallback.locator('h1').isVisible())
    await fallback.setViewportSize({width:390, height:844})
    await fallback.goto(origin + article)
    if (resource === 'anki') {
      await fallback.locator('.sections summary').click()
      await fallback.locator('.sections [href="#example"]').click()
      await fallback.locator('#example').waitFor({state:'visible', timeout:3000})
    }
    const headingBox = await fallback.locator('h1').boundingBox()
    const fallbackNavBox = await fallback.locator('.doc-side').boundingBox()
    assert.ok(headingBox && headingBox.y < 844 * .7,
      'Without JavaScript, mobile readers should reach the article heading near the top')
    assert.ok(fallbackNavBox && fallbackNavBox.y > headingBox.y,
      'Without JavaScript, mobile navigation should follow the article')
    await fallback.close()
    assert.ok(local.entries.length > 0)
    assert.deepEqual(errors, [])
    console.log(resource, browserType.name(), 'passed')
  } finally { await browser.close() }
}
const browsers = process.env.RESOURCE_BROWSER ? [{chromium, webkit}[process.env.RESOURCE_BROWSER]] : [chromium, webkit]
browsers.reduce((done, browserType) => done.then(() => check(browserType)), Promise.resolve()).catch(error => {console.error(error); process.exitCode = 1})
