# betting-lab-audit — the AUDIT BOT

A copy of `aios/betting-lab` (snapshot: see `SOURCE_COMMIT`), run by a separate bot whose only job is to
build the independent auditor's proof (`AUDITOR_REPORT.md`, plan in `AUDIT_PLAN.md`). Paper only. No real money.

## Hard rules (Bayo, 24 Nov 2026: "no disruption or conflict")
- **Never touch the original bot**: never edit, commit or push to `KobOmoba/aios`, never change its scheduled tasks.
- **Never message Bayo's Telegram.** `common.telegram()` is locked; messages go to `audit/outbox.txt`.
  Only Bayo can unlock it (`AUDIT_TELEGRAM_OK=1`), and every message then starts with `[AUDIT BOT]`.
- **Never place or suggest real bets.** This bot measures; the original bot picks.
- **The ledger is append-only.** Never edit or delete a line of `audit/ledger.jsonl`. Results go in separate files.
- Never invent prices, results or numbers. If a data source fails, log it and move on.
- **Pre-registered test running (step 8):** never edit `PREREGISTRATION.md` and never change the root `*.py` engine files
  until `audit/PREREG_RESULT.md` exists (a change voids the test). Never write a verdict before 500 picks.
- Build the plan **one step at a time**; a new step starts only after Bayo's OK (Bike Method).

## Every run
1. `bash run_audit.sh` (morning) or `bash run_audit.sh --tonight` (after 15:00 Nigeria time): refreshes data, freezes
   today's judgements, verifies the chain, reads SportyBet's flag prices.
2. Commit + push to `main`: `git add -A && git commit -m "audit: <date>" && git push origin HEAD:main`.
3. **Closing prices (step 2): stay on after the push.** Run `python3 audit/clv.py close --until-utc 17:35` (morning run)
   or `python3 audit/clv.py close` (tonight run) as a background command with a 2-hour limit. When it ends without
   printing `DONE`, start it again; stop once it prints `DONE`. Wait for the background command; don't poll with sleep.
   Then `python3 audit/clv.py verify`, `python3 audit/clv.py report`, commit ("audit: <date> closing prices") and push.
4. If `audit/ledger.py verify` or `audit/clv.py verify` says BROKEN: never repair the file. Write the message into
   `audit/ALERT.md`, commit, push, stop.

## Websites
- SportyBet: public pages only, through `audit/sb_fetch.js` (Playwright). No login, no account, no bets.
- 1xBet: prices sit behind a Cloudflare bot check. Do **not** try to get around it; 1xBet is not read.

## Owner
Bayo works from an Android phone: short, plain answers; phone tap steps; never assume a laptop.
