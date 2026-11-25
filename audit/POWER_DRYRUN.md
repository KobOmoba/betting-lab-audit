# Dry run: "power" margin removal v the present council (Bayo 25 Nov: "First test and let see its prediction compare to the present bot")

_25 Nov 2026, games of Thu 26 Nov. Two copies of the live council (version 4a2f64c6b5b2), identical except `consensus.py`:
present = proportional margin removal, test = power margin removal. Telegram off; the original bot was not touched._

- **Same games compared:** 125 bids (101 with a market check). Copy B, which ran 10 minutes later, also saw 33 new Egyptian bids; they are left out.
- **Market's chance moved** by −3.6 to +4.0 points (average +0.4): strong favourites went **up** (e.g. Esteli v Rancho Santana, Away Under 1.5:
  93.8% → 97.8%) and long shots went **down** (e.g. Nong Bua Pitchaya v Muang Loei, GG: 42.8% → 40.2%), as the history test predicted.
- **Picks: identical.** Both chose the same 2 legs (🟢 Barcelona SC v Ind. del Valle, Home Under 2.5; 💎 Municipal v Aurora, Under 3.5).
  No bid crossed the 🟢 85% line or the 💎 +5% value line.
- **Verdict on one day:** the change is small and safe, and it did not change the list. Whether it picks better can only be shown over
  many days with results, by running both versions side by side.

## Found during the test (present bot)
The 🟢 leg is **Barcelona SC v Ind. del Valle (Ecuador)**, but the Telegram line points to SportyBet's **"Barcelona v Celta" at 3.00**.
That is a different match (Spain), so the price check and the instruction point at the wrong game. A 🟢 85%+ leg priced at 3.00
(SportyBet's view: about 33%) is the sign. This belongs to the original bot's chat to fix.
