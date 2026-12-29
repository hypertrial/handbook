// Browser regression checks for legacy links and filtering.
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const { chromium } = require('./shared/browser/node_modules/playwright')
const root = path.resolve(__dirname, '../dist/site')
const origin = 'https://handbook.hypertrial.ai'

async function run() {
  const browser = await chromium.launch()
  try {
    for (const js of [false, true]) {
      const context = await browser.newContext({ javaScriptEnabled: js, viewport: { width: 1280, height: 900 } })
      const page = await context.newPage()
      const errors = []
      page.on('pageerror', error => errors.push(error.message))
      await page.route(`${origin}/**`, route => {
        const requestPath = new URL(route.request().url()).pathname
        const file = path.join(root, requestPath, requestPath.endsWith('/') ? 'index.html' : '')
        if (!file.startsWith(root + path.sep) || !fs.existsSync(file)) return route.abort()
        return route.fulfill({ path: file })
      })
      await page.goto(`${origin}/v1.0.0/#verification`)
      if (js) {
        await page.waitForURL(`${origin}/v1.0.0/verification/`)
        assert.equal(await page.locator('h1').innerText(), 'Verification')
      } else {
        assert.equal(await page.locator('#verification').getAttribute('href'), '/v1.0.0/verification/')
      }
      await page.goto(`${origin}/v1.0.0/#search`)
      assert.equal(await page.locator('#search').count(), 1)
      await page.goto(`${origin}/`)
      if (js) {
        await page.locator('[data-family-filter]').first().uncheck()
        assert.match(await page.locator('.handbook-overview-count').innerText(), /^\d+ of 218 terms$/)
        assert.notEqual(await page.locator('.handbook-overview-count').innerText(), '218 of 218 terms')
        assert.equal(await page.locator('.handbook-overview-reset').isVisible(), true)
        for (const filter of await page.locator('[data-family-filter]').all()) await filter.uncheck()
        assert.equal(await page.locator('.handbook-count').innerText(), '0 of 218 terms')
        assert.equal(await page.locator('.handbook-overview-count').innerText(), '0 of 218 terms')
        assert.equal(await page.locator('.handbook-overview-empty').isVisible(), true)
        assert.equal(await page.locator('.letters').isHidden(), true)
        await page.locator('.handbook-overview-reset').focus()
        await page.keyboard.press('Enter')
        assert.equal(await page.locator('.handbook-overview-count').innerText(), '218 of 218 terms')
        assert.equal(await page.locator('.handbook-overview-empty').isHidden(), true)
        assert.equal(await page.locator('.handbook-overview-reset').isHidden(), true)
        assert.equal(await page.locator('#top').evaluate(element => document.activeElement === element), true)
        for (const filter of await page.locator('[data-family-filter]').all()) await filter.uncheck()
        assert.equal(await page.locator('#group-A').isHidden(), true)
        await page.evaluate(() => { location.hash = '#group-A' })
        await page.waitForFunction(() => !document.getElementById('group-A').hidden)
        assert.equal(await page.locator('.handbook-count').innerText(), '218 of 218 terms')
        const rect = await page.locator('#group-A').boundingBox()
        assert.ok(rect && rect.y >= 0 && rect.y < 250, 'restored section is scrolled into view')
        await page.setViewportSize({ width: 390, height: 844 })
        await page.goto(`${origin}/`)
        await page.locator('#open-menu').click()
        for (const filter of await page.locator('[data-family-filter]').all()) await filter.uncheck()
        await page.locator('#close-menu').click()
        assert.equal(await page.locator('.handbook-overview-empty').isVisible(), true)
        await page.locator('.handbook-overview-reset').click()
        assert.equal(await page.locator('.handbook-overview-count').innerText(), '218 of 218 terms')
        assert.equal(await page.locator('#group-A').isVisible(), true)
      }
      assert.deepEqual(errors, [])
      await context.close()
    }
    console.log('Handbook legacy link and filter browser tests passed')
  } finally {
    await browser.close()
  }
}
run().catch(error => { console.error(error); process.exitCode = 1 })
