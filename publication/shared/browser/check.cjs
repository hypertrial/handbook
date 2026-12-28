// Exercise the generated public files only. No local server or live accounts needed.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const { chromium, webkit } = require('playwright')
const directory = path.resolve(__dirname, '../../../dist/site')
const source = fs.readFileSync(path.join(directory, 'index.html'), 'utf8')
const origin = new URL(source.match(/rel="canonical" href="([^"]+)"/)[1]).origin
const resource = new URL(origin).hostname.split('.')[0]
const routes = resource === 'standards' ? ['/', '/make/'] : ['/']

async function check(browserType) {
  const browser = await browserType.launch()
  try {
    const page = await browser.newPage()
    const errors = []
    page.on('pageerror', e => errors.push(e.message))
    function serve(route) {
      const url = new URL(route.request().url())
      const file = path.join(directory, url.pathname, url.pathname.endsWith('/') ? 'index.html' : '')
      if (url.origin !== origin || !file.startsWith(directory + path.sep) || !fs.existsSync(file)) {
        errors.push(url.href)
        return route.abort()
      }
      return route.fulfill({ path: file })
    }
    await page.route('**/*', serve)
    for (const width of [320, 390, 680, 768, 1280]) {
      await page.setViewportSize({ width, height: 900 })
      for (const route of routes) {
        await page.goto(origin + route)
        await page.evaluate(() => document.fonts.ready)
        const controls = page.locator('header nav > a, header nav summary')
        assert.deepEqual(await controls.allInnerTexts(), ['Research Labs', 'Resources', 'GitHub'])
        const rows = await controls.evaluateAll(nodes => nodes.map(node => node.getBoundingClientRect().top))
        assert.equal(new Set(rows).size, 1, 'navigation should fit one row')
        assert.equal(await page.locator('nav[aria-label="Resources"], .resource-bar').count(), 0)
        const edition = page.locator('main .version-link')
        assert.ok(await edition.isVisible())
        assert.equal(await edition.getAttribute('href'), '/v1.0.0/')
        assert.equal(await edition.innerText(), {handbook: 'Handbook', standards: 'Standards', anki: 'Anki'}[resource] + ' v1.0.0')
        assert.equal(await page.locator('header .ht-brand').getAttribute('href'), 'https://www.hypertrial.ai/')
        assert.deepEqual(await page.locator('footer a').allTextContents(), ['GitHub', 'LinkedIn', 'X', 'Contact', 'Privacy', 'Terms'])
        assert.deepEqual(await page.locator('footer a').evaluateAll(nodes => nodes.map(n => n.href)), [
          'https://github.com/hypertrial', 'https://www.linkedin.com/company/hypertrialai', 'https://x.com/hypertrialai',
          'mailto:matt@hypertrial.ai', 'https://www.hypertrial.ai/privacy', 'https://www.hypertrial.ai/terms'
        ])
        if (route === '/') {
          const titles = {handbook: 'Hypertrial Handbook', standards: 'Engineering Standards', anki: 'Learn the Language of Assurance'}
          assert.equal(await page.locator('.lab-hero h1').textContent(), titles[resource])
          assert.ok(await page.locator('.lab-hero svg').isVisible())
        }
        assert.equal(await page.locator('h1').count(), 1)
        if (browserType === chromium) await page.keyboard.press('Tab')
        else await page.locator('.ht-skip').focus()
        assert.ok(await page.locator('.ht-skip:focus').count())
        await page.keyboard.press('Enter')
        assert.equal(await page.evaluate(() => document.activeElement.id), 'main')
        const menu = page.locator('header summary').first()
        await menu.focus()
        await page.keyboard.press('Enter')
        assert.ok(await page.getByRole('link', {name: 'TitanSkies'}).isVisible())
        assert.ok(await page.getByRole('link', {name: 'TravelCanary'}).isVisible())
        await page.getByRole('link', {name: 'TitanSkies'}).focus()
        await page.locator('header .resources-menu summary').hover()
        assert.ok(await page.getByRole('link', {name: 'TitanSkies'}).evaluate(el => el === document.activeElement))
        assert.equal(await page.locator('header .resources-menu').evaluate(el => el.open), false)
        await page.keyboard.press('Escape')
        assert.ok(await page.locator('header summary:focus').count())
        assert.equal(await page.locator('header details[open]').count(), 0)
        const resourceMenu = page.locator('header .resources-menu')
        const resourceSummary = resourceMenu.locator('summary')
        await resourceSummary.focus()
        await page.keyboard.press('Enter')
        assert.deepEqual(await resourceMenu.locator('a').allTextContents(), ['Standards', 'Handbook', 'Anki'])
        assert.deepEqual(await resourceMenu.locator('a').evaluateAll(nodes => nodes.map(n => [n.href, n.target])), [
          ['https://standards.hypertrial.ai/', ''], ['https://handbook.hypertrial.ai/', ''], ['https://anki.hypertrial.ai/', '']
        ])
        assert.ok(await resourceMenu.locator('a').first().isVisible())
        await page.keyboard.press('Escape')
        assert.ok(await resourceSummary.evaluate(el => el === document.activeElement))
        await menu.hover()
        assert.ok(await menu.locator('..').evaluate(el => el.open))
        await resourceSummary.hover()
        assert.ok(await resourceMenu.evaluate(el => el.open))
        assert.equal(await menu.locator('..').evaluate(el => el.open), false)
        await page.locator('main').click({ position: { x: 5, y: 5 } })
        assert.equal(await resourceMenu.evaluate(el => el.open), false)
        for (const size of [200, 100]) {
          const fits = await page.evaluate(percent => {
            document.documentElement.style.fontSize = percent + '%'
            return document.documentElement.scrollWidth <= innerWidth
          }, size)
          if (width === 320 && size === 200) {
            assert.equal(await page.locator('header').evaluate(el => getComputedStyle(el).position), 'relative')
            await menu.press('Enter')
            await page.locator('header').getByRole('link', { name: 'TitanSkies' }).click({ trial: true })
            await page.keyboard.press('Escape')
          }
          if (route === '/make/') {
            const tables = await page.locator('.std-table-scroll').evaluateAll(nodes => nodes.map(node => ({
              overflow: node.scrollWidth > node.clientWidth,
              hint: node.previousElementSibling.getBoundingClientRect().height > 0
            })))
            assert.ok(tables.length > 0 && tables.every(t => t.overflow === t.hint))
          }
          assert.ok(fits, resource + route + ' overflow at ' + width + 'px, ' + size + '%')
        }
        if (browserType === chromium && [320, 1280].includes(width)) {
          await page.addScriptTag({ path: require.resolve('axe-core/axe.min.js') })
          const findings = await page.evaluate(async () => {
            const result = await axe.run(document, {runOnly: {type: 'tag',
              values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']}})
            return result.violations.filter(v => ['serious','critical'].includes(v.impact))
              .map(v => [v.id, v.nodes[0].target])
          })
          assert.deepEqual(findings, [])
        }
        if (route !== '/') continue
        if (resource === 'standards') {
          await page.locator('.hero-actions .button').click()
          assert.equal(await page.evaluate(() => document.activeElement.id), 'standard-search')
          const heading = await page.locator('#search-heading').boundingBox()
          const header = await page.locator('header').boundingBox()
          assert.ok(heading.y >= header.y + header.height, `search heading stays below the header at ${width}px: ${heading.y} vs ${header.y + header.height}`)
          const failure = width === 320 ? { json: { error: 'unavailable' } } : { status: 503 }
          await page.route('**/search-index.json', r => r.fulfill(failure), { times: 1 })
          await page.fill('#standard-search', 'required check')
          await page.locator('#retry-search').click()
          assert.equal(await page.inputValue('#standard-search'), 'required check')
          await page.locator('#search-results a').first().waitFor()
          await page.fill('#standard-search', 'zz_no_match')
          await page.getByText('0 standards found', {exact: true}).waitFor()
        } else if (resource === 'handbook') {
          await page.locator('.hero-actions .button').click()
          assert.equal(await page.evaluate(() => document.activeElement.id), 'search-input')
          if (width === 320 && browserType === chromium) {
            await page.emulateMedia({ forcedColors: 'active' })
            await page.keyboard.press('Tab')
            const focused = page.locator('.chip:focus-visible')
            assert.equal(await focused.count(), 1)
            assert.ok(await focused.evaluate(el => {
              const style = getComputedStyle(el)
              return style.outlineStyle !== 'none' && parseFloat(style.outlineOffset) > 0
            }), 'selected filters still need a separate keyboard focus ring')
            await page.emulateMedia({ forcedColors: 'none' })
          }
          await page.locator('[data-filter=assurance]').focus()
          await page.keyboard.press('/')
          assert.equal(await page.evaluate(() => document.activeElement.id), 'search-input')
          await page.fill('#search-input', 'zz_no_match')
          await page.locator('#empty').waitFor()
          assert.equal(await page.locator('.letters a:visible').count(), 0)
          await page.locator('#reset-filters').click()
          assert.equal(await page.evaluate(() => document.activeElement.id), 'search-input')
          assert.equal(await page.inputValue('#search-input'), '')
          const before = await page.locator('article.term:visible').count()
          await page.locator('[data-filter=assurance]').click()
          assert.ok(await page.locator('article.term:visible').count() < before)
          await page.fill('#search-input', 'data')
          assert.deepEqual(await page.locator('.letters a:visible').evaluateAll(links => links.map(a => a.hash)),
            await page.locator('section.group:visible').evaluateAll(groups => groups.map(g => '#' + g.id)))
          await page.locator('.letters a:visible').first().click()
          assert.equal(await page.inputValue('#search-input'), 'data')
          await page.locator('#reset-filters').click()
          assert.equal(await page.locator('article.term:visible').count(), before)
        } else if (resource === 'anki') {
          assert.equal(await page.locator('#import a[download]').getAttribute('href'),
            await page.locator('.hero-actions .button').getAttribute('href'))
          const samples = page.locator('main details summary')
          assert.equal(await samples.count(), 3)
          await samples.last().click()
          assert.ok(await page.locator('main details[open] a').isVisible())
        } else throw Error('Unknown resource')
      }
    }
    if (resource === 'standards') {
      for (const [width, height] of [[320, 460], [667, 200], [667, 320]]) {
        await page.setViewportSize({ width, height })
        await page.goto(origin)
        await page.locator('.hero-actions .button').click()
        const top = await page.locator('header').evaluate(el => el.getBoundingClientRect().bottom)
        const heading = await page.locator('#search-heading').boundingBox()
        const label = await page.locator('.std-search label').boundingBox()
        const field = await page.locator('#standard-search').boundingBox()
        assert.ok(!heading || heading.y >= top)
        assert.ok(label.y >= top && field.y + field.height <= height)
      }
    }
    const touch = await browser.newPage({ hasTouch: true, isMobile: true, viewport: { width: 390, height: 844 } })
    await touch.route('**/*', route => {
      if (route.request().url() === 'https://standards.hypertrial.ai/' && route.request().isNavigationRequest() && touch.url() !== 'about:blank') return route.fulfill({ body: 'destination' })
      return serve(route)
    })
    await touch.goto(origin + '/v1.0.0/')
    await touch.locator('header .resources-menu summary').tap()
    await touch.locator('header .resources-menu a').first().tap()
    await touch.waitForURL('https://standards.hypertrial.ai/')
    assert.equal(await touch.locator('body').textContent(), 'destination')
    await touch.close()
    if (resource !== 'anki') {
      const fallback = await browser.newPage({ javaScriptEnabled: false })
      await fallback.route('**/*', serve)
      await fallback.goto(origin)
      assert.equal(await fallback.locator('input[type=search]:visible').count(), 0)
      await fallback.locator('.hero-actions .button').click()
      assert.equal(new URL(fallback.url()).hash, resource === 'standards' ? '#standards' : '#search')
      await fallback.close()
    }
    assert.deepEqual(errors, [])
    console.log(resource, browserType.name(), 'passed')
  } finally {
    await browser.close()
  }
}
check(chromium).then(() => check(webkit)).catch(error => {
  console.error(error)
  process.exitCode = 1
})
