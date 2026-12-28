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
    await page.route('**/*', route => {
      const url = new URL(route.request().url())
      const file = path.join(directory, url.pathname, url.pathname.endsWith('/') ? 'index.html' : '')
      if (url.origin !== origin || !file.startsWith(directory + path.sep) || !fs.existsSync(file)) {
        errors.push(url.href)
        return route.abort()
      }
      return route.fulfill({ path: file })
    })
    for (const width of [320, 390, 768, 1280]) {
      await page.setViewportSize({ width, height: 900 })
      for (const route of routes) {
        await page.goto(origin + route)
        await page.evaluate(() => document.fonts.ready)
        const resources = page.locator('nav[aria-label="Resources"]')
        assert.deepEqual(await resources.getByRole('link').allTextContents(), ['Handbook', 'Standards', 'Anki'])
        assert.equal(await resources.locator('[aria-current]').textContent(), {handbook: 'Handbook', standards: 'Standards', anki: 'Anki'}[resource])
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
        const menu = page.locator('header summary')
        await menu.focus()
        await page.keyboard.press('Enter')
        assert.ok(await page.getByRole('link', {name: 'TitanSkies'}).isVisible())
        assert.ok(await page.getByRole('link', {name: 'TravelCanary'}).isVisible())
        await page.keyboard.press('Escape')
        assert.ok(await page.locator('header summary:focus').count())
        assert.equal(await page.locator('header details[open]').count(), 0)
        for (const size of [200, 100]) {
          const fits = await page.evaluate(percent => {
            document.documentElement.style.fontSize = percent + '%'
            return document.documentElement.scrollWidth <= innerWidth
          }, size)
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
          await page.fill('#standard-search', 'required check')
          await page.locator('#search-results a').first().waitFor()
          await page.fill('#standard-search', 'zz_no_match')
          await page.getByText('0 standards found', {exact: true}).waitFor()
        } else if (resource === 'handbook') {
          await page.keyboard.press('/')
          assert.equal(await page.evaluate(() => document.activeElement.id), 'search-input')
          await page.fill('#search-input', 'zz_no_match')
          await page.locator('#empty').waitFor()
          await page.fill('#search-input', '')
          const before = await page.locator('article.term:visible').count()
          await page.locator('[data-filter=assurance]').click()
          assert.ok(await page.locator('article.term:visible').count() < before)
        } else if (resource === 'anki') {
          const samples = page.locator('main details summary')
          assert.equal(await samples.count(), 3)
          await samples.last().click()
          assert.ok(await page.locator('main details[open] a').isVisible())
        } else throw Error('Unknown resource')
      }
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
