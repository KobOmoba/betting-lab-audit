# Original bot's Ticket 1, 24 Nov 2026 (from Bayo's screenshots)

**Source:** 4 Telegram screenshots of the original bot ("Daily schedule"), sent to the audit bot by Bayo.
Bayo says the bot sent the message earlier in the day. The phone clock reads 18:27–18:28 Nigeria time on the screenshots, and the audit bot got them at about 18:30 Nigeria time.
The files and their checksums are in this folder (`SHA256SUMS`).

**This is NOT a frozen audit entry.** The audit bot did not see these picks before kick-off,
so they can't be used as before-kick-off proof. They are **not** in `audit/ledger.jsonl`, which still only gets new lines added and nothing changed.
I copied them by hand from the screenshots. I invented nothing, and anything the screenshots cut off is left out.

Ticket header: `TICKET 1 · combined fair odds 7.00 · 19 picks`.
Times are as shown in the message (Nigeria time).

| # | Time | Game [league] | Pick | SportyBet market | Bot | Model | Fair price | Note |
|---|---|---|---|---|---|---|---|---|
| 1 | 18:00 | Tafic FC v Morupule [botswana] | Morupule doesn't lose by 3+ | Handicap 0:3, Away | 95% | 91% | 1.09 | |
| 2 | 18:45 | Bodo/Glimt v LASK [europe] | Bodo/Glimt Over 0.5 | Bodo/Glimt Over/Under | 91% | 87% | 1.15 | key players fit |
| 3 | 18:45 | Galatasaray v Aston Villa [europe] | Galatasaray doesn't lose by 3+ | Handicap 3:0, Home | 93% | 87% | 1.15 | |
| 4 | 19:00 | Juve Stabia v Catanzaro [italy] | Catanzaro doesn't lose by 3+ | Handicap 0:3, Away | 90% | 90% | 1.11 | |
| 5 | 20:00 | Cesena v Ascoli [italy] | Cesena doesn't lose by 3+ | Handicap 3:0, Home | 95% | 90% | 1.11 | |
| 6 | 20:00 | Entella v Verona [italy] | Entella doesn't lose by 3+ | Handicap 3:0, Home | 93% | 92% | 1.09 | |
| 7 | 20:00 | L.R. Vicenza v Carrarese [italy] | L.R. Vicenza doesn't lose by 3+ | Handicap 3:0, Home | 95% | 94% | 1.06 | |
| 8 | 20:45 | Bristol City v Wrexham [england] | Wrexham doesn't lose by 3+ | Handicap 0:3, Away | 93% | 94% | 1.08 | |
| 9 | 20:45 | Portsmouth v West Ham [england] | Portsmouth doesn't lose by 3+ | Handicap 3:0, Home | 87% | 89% | 1.15 | |
| 10 | 20:45 | Sheffield Utd v Southampton [england] | Southampton doesn't lose by 3+ | Handicap 0:3, Away | 95% | 95% | 1.05 | |
| 11 | 20:45 | Arbroath v Airdrieonians [scotland] | Airdrieonians doesn't lose by 3+ | Handicap 0:3, Away | 93% | 87% | 1.15 | |
| 12 | 20:45 | Ayr v Inverness [scotland] | Ayr doesn't lose by 3+ | Handicap 3:0, Home | 90% | 90% | 1.11 | |
| 13 | 20:45 | Ross County v Stenhousemuir [scotland] | Stenhousemuir doesn't lose by 3+ | Handicap 0:3, Away | 90% | 89% | 1.12 | |
| 14 | 21:00 | Feyenoord v FC Porto [europe] | Feyenoord doesn't lose by 3+ | Handicap 3:0, Home | 93% | 90% | 1.11 | |
| 15 | 21:00 | RB Leipzig v Lens [europe] | RB Leipzig Over 0.5 | RB Leipzig Over/Under | 91% | 93% | 1.07 | key players fit |
| 16 | 21:00 | Rangers v Aberdeen [scotland] | Rangers Over 0.5 | Rangers Over/Under | 97% | 91% | 1.10 | key players fit |
| 17 | 00:30 | Universidad Central v Anzoategui FC [venezuela] | Anzoategui FC doesn't lose by 3+ | Handicap 0:3, Away | 87% | 90% | 1.15 | |
| 18 | 02:30 | America De Cali v Dep. Cali [colombia] | Dep. Cali doesn't lose by 3+ | Handicap 0:3, Away | 93% | 94% | 1.08 | |
| 19 | 04:00 | San Jose Earthquakes v Houston Dynamo [usa] | Houston Dynamo doesn't lose by 3+ | Handicap 0:3, Away | 90% | 91% | 1.11 | |

## Compared with the audit copy (frozen 11:30 UTC, 24 Nov)
- 13 of the 19 games are **not in the audit ledger at all**. Its data has none of: Botswana, the Europa games, Cesena,
  Vicenza, the Scottish lower leagues, Venezuela, Colombia or MLS.
- The other 6 games (Catanzaro, Entella, Wrexham, Portsmouth, Southampton, Rangers) **are** in the ledger, but only as
  win / Over 2.5 markets, all `below_bar`. There is no "doesn't lose by 3+" handicap and no team Over 0.5 for these games.
- The audit copy's code already has the 24 Nov rollback (RULEBOOK §K, commit a310169), so the gap is in **which games
  and markets get judged**, not in which engine is used. The audit bot can't read `KobOmoba/aios` (outside its access),
  so the exact cause isn't confirmed.
