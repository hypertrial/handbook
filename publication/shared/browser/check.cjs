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
        assert.equal(await page.locator('header nav a').count(), 3)
        assert.equal(await page.locator('h1').count(), 1)
        if (browserType === chromium) await page.keyboard.press('Tab')
        else await page.locator('.ht-skip').focus()
        assert.ok(await page.locator('.ht-skip:focus').count())
        await page.keyboard.press('Enter')
        assert.equal(await page.evaluate(() => document.activeElement.id), 'main')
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
          await page.getByText('0 standards found.', {exact: true}).waitFor()
        } else if (resource === 'handbook') {
          await page.keyboard.press('/')
          assert.equal(await page.evaluate(() => document.activeElement.id), 'search')
          await page.fill('#search', 'zz_no_match')
          await page.locator('#empty').waitFor()
          await page.fill('#search', '')
          const before = await page.locator('article.term:visible').count()
          await page.locator('[data-filter=assurance]').click()
          assert.ok(await page.locator('article.term:visible').count() < before)
        } else if (resource === 'anki') {
          const samples = page.locator('details summary')
          assert.equal(await samples.count(), 3)
          await samples.last().click()
          assert.ok(await page.locator('details[open] a').isVisible())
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
