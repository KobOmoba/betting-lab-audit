# betting-lab-audit — the AUDIT BOT

A copy of `aios/betting-lab` (snapshot: see `SOURCE_COMMIT`), run by a separate bot whose only job is to
build the independent auditor's proof (`AUDITOR_REPORT.md`, plan in `AUDIT_PLAN.md`). Paper only. No real money.

## Hard rules (Bayo, 24 Nov 2026: "no disruption or conflict")
- **Never touch the original bot**: never edit, commit or push to `KobOmoba/aios`, never change its scheduled tasks.
  **Reading aios is allowed only for the council audit** (Bayo 25 Nov: "always Update"): keep a read-only clone at
  `/home/user/aios-ro`: `git -C /home/user/aios-ro pull -q`, or if missing `git clone --depth 1 https://github.com/KobOmoba/aios /home/user/aios-ro`.
  **Never call add_repo in a scheduled run** (it waits for Bayo's tap and blocks the whole run, as on 26 Nov). If the clone fails,
  skip only the council steps, write one line in `audit/COUNCIL_SKIPPED.md` (date + reason) and carry on with everything else.
- **Never message Bayo's main betting Telegram bot.** The copy's root `common.telegram()` stays locked (outbox).
  **The replica** (Bayo 27 Nov: "Let it pick matches... i can give it its own telegram bot... Let it have its own council"): `audit/own/`
  is the replica's OWN council (forked from aios, see `audit/own/FORKED_FROM.txt`); it picks every run and sends ONLY through
  `audit/own/own_send.py` with `AUDIT_TELEGRAM_BOT_TOKEN` / `AUDIT_TELEGRAM_CHAT_ID` (refuses the main bot's token; every message starts
  `[AUDIT BOT]`; without them it holds messages in `audit/outbox.txt`). Changes to the replica's council come only from Bayo.
- **Never place real bets.** Picks are paper, sent only to the replica's own bot.
- **The ledger is append-only.** Never edit or delete a line of `audit/ledger.jsonl`. Results go in separate files.
- Never invent prices, results or numbers. If a data source fails, log it and move on.
- **Pre-registered test running (step 8):** never edit `PREREGISTRATION.md` and never change the root `*.py` engine files
  until `audit/PREREG_RESULT.md` exists (a change voids the test). Never write a verdict before 500 picks.
- Build the plan **one step at a time**; a new step starts only after Bayo's OK (Bike Method).

## Every run
0. Refresh the read-only aios clone (see Hard rules) so the council mirror is current.
1. `bash run_audit.sh` (morning) or `bash run_audit.sh --tonight` (after 15:00 Nigeria time): refreshes data, freezes
   today's judgements, verifies the chain, reads SportyBet's flag prices.
2. Commit + push to `main`: `git add -A && git commit -m "audit: <date>" && git push origin HEAD:main`.
3. **Closing prices (step 2 + council audit): stay on after the push.** Run `python3 audit/clv.py close --until-utc 17:35` (morning run)
   or `python3 audit/clv.py close` (tonight run) as a background command with a 2-hour limit, and in parallel the same for
   `python3 audit/council_audit.py close` (same `--until-utc` rule); each restarts until it prints `DONE`. When it ends without
   printing `DONE`, start it again; stop once it prints `DONE`. Wait for the background command; don't poll with sleep.
   Then `python3 audit/clv.py verify`, `python3 audit/clv.py report`, commit ("audit: <date> closing prices") and push.
4. If `audit/ledger.py verify`, `audit/clv.py verify` or `audit/council_audit.py verify` says BROKEN: never repair the file. Write the message into
   `audit/ALERT.md`, commit, push, stop.

## Websites
- SportyBet: public pages only, through `audit/sb_fetch.js` (Playwright). No login, no account, no bets.
- Sporelo (m.sporelo.com): public pages only, through `audit/sporelo_fetch.js` (backup Nigerian prices, 6 books). No login.
- Oddspedia: Cloudflare bot check; not read.
- 1xBet: prices sit behind a Cloudflare bot check. Do **not** try to get around it; 1xBet is not read.

## Owner
Bayo works from an Android phone: short, plain answers; phone tap steps; never assume a laptop.
