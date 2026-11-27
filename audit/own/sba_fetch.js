// Read-only: SureBetAfrica's public Nigeria odds-comparison pages (8 Nigerian bookmakers side by side). No login, no account,
// no bot-check bypass. Audit decision F (Bayo 25 Nov: "Go ahead" on a second-bookmaker reader; Bangbet routes our server to
// another country's book and MSport hides prices, so this public comparison page is used instead).
// node sba_fetch.js list            -> JSON [{url, date, slug}] of upcoming match pages (home page + every league page)
// node sba_fetch.js pages url1 ...  -> JSON {url: [[{book, odds:[...]}, ...] per table in page order]}
//   table order on a match page: 1X2, OU/2.5, GG/NG, DC (1X, 12, X2), OU/0.5, OU/1.5, OU/3.5, OU/4.5
const { chromium } = require('playwright');
const BASE = 'https://www.surebetafrica.com';
(async () => {
  const [mode, ...urls] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1366, height: 900 } });
  const out = mode === 'list' ? [] : {};
  const links = async () => p.evaluate(() => [...document.querySelectorAll('a[href*="/nigeria/leagues/"]')].map(a => a.href));
  try {
    if (mode === 'list') {
      await p.goto(BASE + '/nigeria/leagues', { timeout: 60000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
      let all = await links();
      await p.goto(BASE + '/nigeria', { timeout: 60000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(5000);
      all = all.concat(await links());
      const leagues = [...new Set(all.filter(l => !/\d{4}-\d{2}-\d{2}\//.test(l)))].slice(0, 40);
      for (const lg of leagues) {
        try { await p.goto(lg, { timeout: 45000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3500); all = all.concat(await links()); } catch (e) { }
      }
      for (const u of new Set(all)) {
        const m = u.match(/\/(\d{4}-\d{2}-\d{2})\/([^/?#]+)/);
        if (m) out.push({ url: u, date: m[1], slug: m[2] });
      }
    } else {
      for (const u of urls) {
        try {
          await p.goto(u, { timeout: 45000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
          out[u] = await p.evaluate(() => [...document.querySelectorAll('table')].map(t => [...t.querySelectorAll('tr')].map(tr => {
            const img = tr.querySelector('img');
            const odds = [...tr.querySelectorAll('td')].map(td => td.innerText.trim()).filter(x => /^\d+(\.\d+)?$/.test(x)).map(Number);
            return img && odds.length ? { book: img.getAttribute('alt') || '', odds } : null;
          }).filter(Boolean)).filter(t => t.length));
        } catch (e) { out[u] = []; }
        await p.waitForTimeout(1500);
      }
    }
  } finally { await b.close(); }
  console.log(JSON.stringify(out));
})();
