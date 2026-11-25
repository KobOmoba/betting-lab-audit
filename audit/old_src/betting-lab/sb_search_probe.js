const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('https://www.sportybet.com/ng/m/search', { timeout: 45000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
  const inp = await p.$('input');
  await inp.fill('Hammarby'); await p.keyboard.press('Enter'); await p.waitForTimeout(6000);
  const html = await p.content();
  const ids = [...new Set((html.match(/sr:match:\d+/g) || []))];
  console.log('ids', ids.slice(0, 10));
  console.log(JSON.stringify(await p.evaluate(() => [...document.querySelectorAll('[data-op*="sr:match:"],[href*="sr:match:"]')].slice(0,8).map(e => [e.getAttribute('data-op')||e.getAttribute('href'), e.innerText.slice(0,80)]))));
  await b.close();
})();
