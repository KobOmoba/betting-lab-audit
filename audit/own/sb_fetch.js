// Read-only SportyBet public pages (no login, no account, no betting). Bayo 23 Nov: "Playwright is given first hand information".
// node sb_fetch.js list            -> JSON [{id, home, away, time}] of today's football (scrolls the page)
// node sb_fetch.js pages id1 id2.. -> JSON {id: pageText} for each match page (slow, one at a time)
const { chromium } = require('playwright');
(async () => {
  const [mode, ...ids] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  const out = mode === 'list' ? [] : {};
  try {
    if (mode === 'list') {
      for (const day of ['today', 'upcoming']) {
        await p.goto(`https://www.sportybet.com/ng/sport/football/${day}`, { timeout: 60000, waitUntil: 'domcontentloaded' });
        await p.waitForTimeout(8000);
        for (let i = 0; i < 25; i++) { await p.mouse.wheel(0, 4000); await p.waitForTimeout(700); }
        const rows = await p.evaluate(() => [...document.querySelectorAll('.match-row')].map(r => {
          const m = r.querySelector('[data-op*="sr:match:"]'); const id = m ? (m.getAttribute('data-op').match(/sr:match:\d+/) || [''])[0] : '';
          const t = r.querySelector('.teams'); const c = r.querySelector('.clock-time');
          return { id, home: t ? t.querySelector('.home-team').innerText : '', away: t ? t.querySelector('.away-team').innerText : '', time: c ? c.innerText.trim() : '' };
        }));
        for (const r of rows) if (r.id && !out.find(x => x.id === r.id)) out.push(r);
      }
    } else {
      for (const id of ids) {
        try {
          await p.goto(`https://www.sportybet.com/ng/sport/football/x/y/a_vs_b/${id}`, { timeout: 60000, waitUntil: 'domcontentloaded' });
          await p.waitForTimeout(7000);
          out[id] = await p.evaluate(() => document.body.innerText);
        } catch (e) { out[id] = ''; }
        await p.waitForTimeout(2000);
      }
    }
  } catch (e) { }
  await b.close();
  process.stdout.write(JSON.stringify(out));
})();
