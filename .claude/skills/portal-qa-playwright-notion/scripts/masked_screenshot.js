// Usage: node masked_screenshot.js <url> <out.png> [width] [storageState.json]
// Captures a screenshot with all inputs masked. Add selectors for names/addresses via MASKS.
const { chromium } = require('playwright');
const [url, out, width = '1440', state] = process.argv.slice(2);
const MASKS = ['input', 'textarea', '[data-pii]'];
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: +width, height: 900 },
    deviceScaleFactor: 2,
    ...(state ? { storageState: state } : {}),
  });
  const page = await ctx.newPage();
  await page.goto(url, { waitUntil: 'networkidle' });
  await page.waitForTimeout(1500); // hydration
  await page.screenshot({ path: out, mask: MASKS.map(s => page.locator(s)) });
  await browser.close();
})();
