const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, pdf, png] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1240, height: 1754 } });
  await page.goto('file://' + path.resolve(html), { waitUntil: 'networkidle' });
  await page.pdf({ path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await page.emulateMedia({ media: 'print' });
  await page.screenshot({ path: png, fullPage: true });
  await browser.close();
  console.log('ok');
})();
