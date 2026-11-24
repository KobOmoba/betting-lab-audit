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
- Build the plan **one step at a time**; a new step starts only after Bayo's OK (Bike Method).

## Every run
1. `bash run_audit.sh` (refreshes data, freezes today's judgements, verifies the chain).
2. Commit + push to `main`: `git add -A && git commit -m "audit: <date>" && git push origin HEAD:main`.

## Owner
Bayo works from an Android phone: short, plain answers; phone tap steps; never assume a laptop.
