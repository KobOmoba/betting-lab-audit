// SportyBet game finder (read-only public pages, no login, no betting). Fixes the "~100 top-league games only" gap (Bayo 24 Nov).
// node sb_search.js '[["Home","Away"], ...]'  -> JSON {"Home|Away": {"id": "sr:match:..", "text": <desktop match page text>}}
const { chromium } = require('playwright');
const toks = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').split(/[^a-z0-9]+/).filter(w => w.length >= 3 && !['fc', 'cf', 'sc', 'club', 'united', 'city', 'real', 'sporting', 'athletic'].includes(w));
const score = (txt, name) => { const t = txt.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); const w = toks(name); return w.length ? w.filter(x => t.includes(x.slice(0, 5))).length / w.length : 0; };
(async () => {
  const games = JSON.parse(process.argv[2] || '[]');
  const b = await chromium.launch(); const p = await b.newPage(); const out = {};
  for (const [home, away] of games) {
    const key = `${home}|${away}`;
    try {
      const q = toks(home).sort((x, y) => y.length - x.length)[0] || home;
      await p.goto('https://www.sportybet.com/ng/m/search', { timeout: 45000, waitUntil: 'domcontentloaded' }); await p.waitForTimeout(3000);
      const inp = await p.$('input'); await inp.fill(q); await p.keyboard.press('Enter'); await p.waitForTimeout(4500);
      // result rows: .search-events-list__item, team names in .team
      const rows = await p.$$('.search-events-list__item');
      let best = null, bestS = 0;
      for (const r of rows) {
        const teams = await r.$$eval('.team', es => es.map(e => e.innerText.trim()));
        if (teams.length < 2) continue;
        const sh = score(teams[0], home), sa = score(teams[1], away);
        if (sh < 0.5 || sa < 0.5) continue;   // BOTH teams must match (audit 26 Nov: "Barcelona SC v Ind. del Valle" was matched to "Barcelona v Celta")
        if (sh + sa > bestS) { best = r; bestS = sh + sa; }
      }
      if (!best || bestS < 1.2) { out[key] = null; continue; }
      const cell = await best.$('.m-info-cell');
      await Promise.all([p.waitForURL(/sr:match:\d+/, { timeout: 15000 }).catch(() => null), (cell || best).click()]);
      const m = p.url().match(/sr:match:\d+/);
      if (!m) { out[key] = null; continue; }
      await p.goto(`https://www.sportybet.com/ng/sport/football/x/y/a_vs_b/${m[0]}`, { timeout: 60000, waitUntil: 'domcontentloaded' });
      await p.waitForTimeout(6500);
      out[key] = { id: m[0], text: await p.evaluate(() => document.body.innerText) };
    } catch (e) { out[key] = null; }
    await p.waitForTimeout(1500);
  }
  await b.close();
  process.stdout.write(JSON.stringify(out));
})();
