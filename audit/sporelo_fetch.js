// Backup Nigerian price source (auditor's fourth review, point 4): Sporelo's public pages, read-only. No login, no account, no bets.
// node audit/sporelo_fetch.js list            -> JSON [{url, home, away, ko_text, league}]
// node audit/sporelo_fetch.js pages URL...    -> JSON {url: {tab: [{book, odds:[...]}]}}  tabs: 1X2, O/U 1.5, O/U 2.5, O/U 3.5, BTTS, DC
const { chromium } = require('playwright');
const TABS = ['1X2', 'O/U 1.5', 'O/U 2.5', 'O/U 3.5', 'BTTS', 'DC'];
const BOOKS = ['Betway', 'MSport', 'BetKing', '1xBet', 'Bet9ja', 'SportyBet', 'Betano', 'NairaBet', 'Melbet', 'BetPawa'];
(async () => {
  const [cmd, ...args] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ locale: 'en-NG', timezoneId: 'Africa/Lagos' });
  const out = cmd === 'list' ? [] : {};
  try {
    if (cmd === 'list') {
      let items = [];
      for (const u of ['https://m.sporelo.com/', 'https://m.sporelo.com/matches', ...args]) {
        await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(7000);
        for (let i = 0; i < 8; i++) { await p.mouse.wheel(0, 20000); await p.waitForTimeout(1200); }
        items = items.concat(await p.evaluate(() => [...document.querySelectorAll('a[href*="/match/"]')].map(a => ({ url: a.href, text: a.innerText }))));
      }
      const seen = new Set();
      for (const it of items) {
        if (seen.has(it.url)) continue;
        const l = it.text.split('\n').map(s => s.trim()).filter(Boolean); const vs = l.indexOf('VS');
        if (vs > 0 || (l.length > 3 && /^\d\d:\d\d$/.test(l[1]))) seen.add(it.url);
        if (vs > 0) out.push({ url: it.url, home: l[vs - 1], away: l[vs + 2], ko_text: l[vs + 1], league: vs > 1 ? l[vs - 2] : '' });
        else if (l.length > 3 && /^\d\d:\d\d$/.test(l[1])) out.push({ url: it.url, home: l[0], away: l[3], ko_text: l[1] + ' ' + l[2], league: '' });
      }
    } else {
      for (const url of args) {
        const res = {};
        try {
          await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(6000);
          for (const tab of TABS) {
            const t = p.getByText(tab, { exact: true }).locator('visible=true').first();
            if (!(await t.count())) continue;
            await t.click({ timeout: 4000 }).catch(() => {}); await p.waitForTimeout(1500);
            const txt = await p.evaluate(() => document.body.innerText);
            const s = txt.indexOf('BOOKMAKERS'); if (s < 0) continue;
            const lines = txt.slice(s).split('\n').map(x => x.trim()).filter(Boolean);
            const rows = []; let cur = null;
            for (const x of lines.slice(1)) {
              if (BOOKS.includes(x)) { cur = { book: x, odds: [] }; rows.push(cur); }
              else if (cur && /^\d+(\.\d+)?$/.test(x)) cur.odds.push(parseFloat(x));
              else if (/^About Sporelo/.test(x)) break;
            }
            res[tab] = rows.filter(r => r.odds.length);
          }
        } catch (e) { res.error = e.message.slice(0, 120); }
        out[url] = res;
      }
    }
  } finally { await b.close(); }
  console.log(JSON.stringify(out));
})();
