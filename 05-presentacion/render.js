const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const html = process.argv[2], pdf = process.argv[3], pngDir = process.argv[4];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto('file://' + path.resolve(html), { waitUntil: 'networkidle' });
  await page.pdf({ path: pdf, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
  const n = await page.$$eval('section.slide', s => s.length);
  for (let i = 0; i < n; i++) {
    const el = (await page.$$('section.slide'))[i];
    await el.screenshot({ path: path.join(pngDir, `s${i + 1}.png`) });
  }
  console.log('slides', n);
  await browser.close();
})();
