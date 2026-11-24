# NATION_PROFILES.md: international-break analysis (Bayo, 7 Nov 2026)

Built by `nation_profiles.py` from data_intl/. Re-run before every international window.
- "Better-form side" = the team whose points per game over its last 15 games is ≥0.7 higher.
- Club effect: after the break, check who was called up (long trips, especially South America and Africa) before backing club 🟢 picks. Treat the first weekend back like a rotation weekend.

## Men

Games since 2024: 3034 · goals/game 2.77 · O1.5 74% · O2.5 51%

| Competition (since 2024, ≥30 games) | Games | Goals/g | O2.5 % | Better-form side wins % | Draw % |
|---|---|---|---|---|---|
| AFC Asian Cup | 51 | 2.59 | 51% | 36% | 27% |
| AFC Asian Cup qualification | 65 | 2.95 | 55% | 91% | 17% |
| ASEAN Championship | 52 | 3.42 | 63% | 83% | 17% |
| African Cup of Nations | 104 | 2.33 | 42% | 76% | 32% |
| African Cup of Nations qualification | 211 | 2.29 | 39% | 71% | 25% |
| Arab Cup | 31 | 2.48 | 52% | 62% | 26% |
| CONCACAF Nations League | 187 | 3.27 | 63% | 73% | 13% |
| CONCACAF Series | 35 | 3.11 | 66% | 73% | 23% |
| Copa América | 32 | 2.19 | 41% | 69% | 28% |
| FIFA Series | 57 | 3.32 | 49% | 50% | 21% |
| FIFA World Cup | 104 | 2.96 | 56% | 84% | 23% |
| FIFA World Cup qualification | 763 | 2.86 | 52% | 70% | 22% |
| Friendly | 729 | 2.66 | 49% | 74% | 25% |
| Gold Cup | 31 | 2.74 | 45% | 43% | 29% |
| Gulf Cup | 30 | 2.67 | 47% | 57% | 23% |
| UEFA Euro | 51 | 2.29 | 45% | 56% | 33% |
| UEFA Nations League | 290 | 2.61 | 51% | 65% | 25% |

**Dominant nations** (last 15 games: scored ≥90%, ≥2.0 goals per game, lost ≤10%):

| Nation | Games | Scored % | GF/g | GA/g | W-D-L | Friendlies in sample |
|---|---|---|---|---|---|---|
| Argentina | 15.0 | 93% | 3.13 | 0.53 | 14.0-0.0-1.0 | 47% |
| Netherlands | 15.0 | 93% | 2.13 | 1.00 | 8.0-6.0-1.0 | 27% |
| Morocco | 15.0 | 93% | 2.07 | 0.67 | 9.0-5.0-1.0 | 40% |

**Coming fixtures with a dominant nation** (next 21 days, from the data file; 0 fixtures listed in total):

- none in the data file yet (check FotMob/web for the window fixtures)

## Women

Games since 2024: 1938 · goals/game 3.36 · O1.5 79% · O2.5 60%

| Competition (since 2024, ≥30 games) | Games | Goals/g | O2.5 % | Better-form side wins % | Draw % |
|---|---|---|---|---|---|
| AFC Asian Cup qualification | 56 | 4.77 | 80% | 90% | 9% |
| Africa Cup of Nations | 60 | 2.70 | 53% | 69% | 25% |
| Africa Cup of Nations qualification | 50 | 2.62 | 48% | 75% | 20% |
| CAF Olympic Qualifying Tournament | 46 | 3.96 | 57% | 100% | 15% |
| CONCACAF Championship qualification | 56 | 5.66 | 82% | 87% | 9% |
| CONMEBOL Nations League | 36 | 3.06 | 56% | 92% | 25% |
| FIFA World Cup qualification | 200 | 3.55 | 66% | 92% | 11% |
| Friendly | 589 | 3.16 | 57% | 78% | 18% |
| UEFA Euro | 31 | 3.42 | 65% | 78% | 16% |
| UEFA Euro qualification | 191 | 3.03 | 59% | 71% | 16% |
| UEFA Nations League | 188 | 3.08 | 60% | 62% | 18% |

**Dominant nations** (last 15 games: scored ≥90%, ≥2.0 goals per game, lost ≤10%):

| Nation | Games | Scored % | GF/g | GA/g | W-D-L | Friendlies in sample |
|---|---|---|---|---|---|---|
| Puerto Rico | 12.0 | 92% | 4.50 | 0.67 | 10.0-1.0-1.0 | 33% |

**Coming fixtures with a dominant nation** (next 21 days, from the data file; 0 fixtures listed in total):

- none in the data file yet (check FotMob/web for the window fixtures)


## Men's window fixtures (9–18 Nov 2026, from FotMob) with both sides' last-15 form

Flag: **gap** = points-per-game gap ≥0.7 (better-form side won 65–91% of these since 2024, by competition); **dom** = a dominant nation.

| UTC | Competition | Match | Home last 15 (GF-GA, W-D-L) | Away last 15 | Flag |
|---|---|---|---|---|---|
| 11-11 12:00 | Friendlies | Vietnam v Chinese Taipei | 2.5-0.5, 11-2-2 | n/a |  |
| 11-12 06:00 | Friendlies | New Zealand v India | 1.1-1.9, 2-4-9 | 0.7-1.7, 1-5-9 |  |
| 11-12 15:00 | Africa Cup of Nations Qualification Grp. C | Ghana v Somalia | 0.9-1.5, 4-2-9 | 0.5-1.5, 1-5-9 |  |
| 11-12 15:00 | Friendlies | Uzbekistan v Russia | 1.3-1.6, 5-3-7 | 2.3-0.7, 9-4-2 | gap → Russia |
| 11-12 16:00 | Africa Cup of Nations Qualification Grp. D | Guinea v Eritrea | 1.0-0.8, 5-5-5 | n/a |  |
| 11-12 16:00 | Africa Cup of Nations Qualification Grp. E | DR Congo v Sierra Leone | 1.2-0.9, 6-4-5 | 1.1-1.3, 5-3-7 |  |
| 11-12 16:00 | Africa Cup of Nations Qualification Grp. E | Equatorial Guinea v Zimbabwe | 0.7-1.5, 3-3-9 | 1.1-1.3, 4-3-8 |  |
| 11-12 16:00 | Africa Cup of Nations Qualification Grp. L | Madagascar v Guinea-Bissau | 1.7-1.8, 6-2-7 | 0.9-1.3, 3-4-8 |  |
| 11-12 17:00 | Friendlies | Lithuania v Suriname | 0.9-1.5, 3-4-8 | 1.3-1.3, 4-6-5 |  |
| 11-12 17:00 | UEFA Nations League A Grp. 1 | Turkiye v Belgium | n/a | 2.7-1.0, 9-3-3 |  |
| 11-12 17:00 | UEFA Nations League C Grp. 2 | Armenia v Cyprus | 0.9-2.3, 2-4-9 | 1.4-1.3, 5-4-6 |  |
| 11-12 17:30 | Friendlies | Malta v Eswatini | 1.1-1.8, 6-3-6 | 0.6-2.1, 0-5-10 | gap → Malta |
| 11-12 19:00 | Africa Cup of Nations Qualification Grp. C | Ivory Coast v Gambia | 1.7-0.8, 10-1-4 | 2.2-1.6, 7-3-5 |  |
| 11-12 19:00 | Africa Cup of Nations Qualification Grp. G | Cameroon v Namibia | 1.2-0.7, 8-3-4 | 0.5-1.5, 3-4-8 | gap → Cameroon |
| 11-12 19:00 | Africa Cup of Nations Qualification Grp. J | Senegal v Sudan | 1.7-1.2, 8-2-5 | 0.5-1.6, 3-2-10 | gap → Senegal |
| 11-12 19:00 | CONCACAF Nations League B Grp. 1 | Cayman Islands v Guyana | 0.7-1.8, 3-3-9 | 2.9-1.3, 12-0-3 | gap → Guyana |
| 11-12 19:00 | CONCACAF Nations League B Grp. 2 | Barbados v Guadeloupe | 1.9-1.9, 5-4-6 | 1.3-1.4, 6-2-7 |  |
| 11-12 19:00 | CONCACAF Nations League Play-In | Aruba v Martinique | 1.7-1.9, 7-2-6 | 0.8-1.3, 2-6-7 | gap → Aruba |
| 11-12 19:45 | UEFA Nations League A Grp. 1 | Italy v France | 2.3-1.0, 11-2-2 | 2.3-1.1, 11-1-3 |  |
| 11-12 19:45 | UEFA Nations League A Grp. 3 | Czechia v Spain | 1.5-1.6, 4-4-7 | 2.0-0.5, 12-3-0 | gap → Spain |
| 11-12 19:45 | UEFA Nations League A Grp. 3 | England v Croatia | 2.5-1.1, 11-1-3 | 1.6-2.1, 8-0-7 |  |
| 11-12 19:45 | UEFA Nations League C Grp. 1 | Albania v Finland | 1.2-0.9, 8-1-6 | 1.5-1.3, 6-2-7 |  |
| 11-12 19:45 | UEFA Nations League C Grp. 1 | San Marino v Belarus | 0.4-3.8, 0-1-14 | 1.3-1.8, 5-4-6 | gap → Belarus |
| 11-12 19:45 | UEFA Nations League C Grp. 2 | Montenegro v Latvia | 1.5-1.7, 7-3-5 | 0.5-1.5, 0-6-9 | gap → Montenegro |
| 11-12 20:00 | Africa Cup of Nations Qualification Grp. F | Benin v Central African Republic | 0.9-1.7, 6-2-7 | 0.5-2.3, 2-2-11 | gap → Benin |
| 11-12 20:00 | CONCACAF Nations League B Grp. 3 | Bonaire v Cuba | 1.1-2.1, 3-0-12 | 1.4-1.7, 5-4-6 |  |
| 11-12 23:00 | CONCACAF Nations League Play-In | Antigua and Barbuda v Trinidad and Tobago | 0.9-1.7, 3-2-10 | 0.9-2.0, 1-6-8 |  |
| 11-13 00:00 | CONCACAF Nations League A Championship Playoff | Curacao v Panama | n/a | 1.3-1.5, 4-6-5 |  |
| 11-13 12:00 | Friendlies | Chinese Taipei v Kyrgyzstan | n/a | 1.5-1.6, 4-4-7 |  |
| 11-13 12:00 | Friendlies | Singapore v Paraguay | 1.4-1.5, 7-3-5 | 1.2-1.0, 7-3-5 |  |
| 11-13 13:00 | Africa Cup of Nations Qualification Grp. G | Comoros v Congo | 1.0-1.3, 4-4-7 | 0.6-2.0, 1-4-8 |  |
| 11-13 13:00 | Africa Cup of Nations Qualification Grp. I | Zambia v Burundi | 0.8-1.7, 5-2-8 | 1.1-1.1, 4-3-8 |  |
| 11-13 13:00 | Africa Cup of Nations Qualification Grp. J | Mozambique v Ethiopia | 1.1-1.9, 4-2-9 | 1.1-1.3, 6-1-8 |  |
| 11-13 14:00 | Friendlies | Kuwait v Syria | 1.2-2.1, 2-4-9 | 1.7-1.1, 7-4-4 | gap → Syria |
| 11-13 14:30 | Friendlies | Saudi Arabia v South Korea | 1.1-1.0, 6-4-5 | 1.3-1.1, 8-1-6 |  |
| 11-13 14:45 | Friendlies | Qatar v Australia | 0.7-1.3, 3-6-6 | 1.2-1.2, 5-4-6 |  |
| 11-13 16:00 | Africa Cup of Nations Qualification Grp. A | Gabon v Lesotho | 1.8-1.7, 6-2-7 | 0.7-1.6, 4-4-7 |  |
| 11-13 16:00 | Africa Cup of Nations Qualification Grp. D | South Africa v Kenya | 1.3-0.9, 7-3-5 | 1.3-1.6, 4-6-5 |  |
| 11-13 16:00 | Africa Cup of Nations Qualification Grp. F | Burkina Faso v Mauritania | 1.6-1.5, 8-3-4 | 0.7-1.2, 3-5-7 | gap → Burkina Faso |
| 11-13 16:00 | Africa Cup of Nations Qualification Grp. H | Tunisia v Libya | 1.2-1.9, 3-6-6 | 0.9-0.9, 4-8-3 |  |
| 11-13 16:00 | Africa Cup of Nations Qualification Grp. K | Cape Verde v Liberia | 1.3-1.5, 3-7-5 | 1.1-1.7, 4-3-8 |  |
| 11-13 16:00 | Africa Cup of Nations Qualification Grp. L | Nigeria v Tanzania | 1.9-1.1, 8-5-2 | 0.9-1.3, 1-5-9 | gap → Nigeria |
| 11-13 16:10 | Friendlies | UAE v Honduras | n/a | 1.0-1.0, 4-6-5 |  |
| 11-13 17:00 | UEFA Nations League C Grp. 3 | Moldova v Kazakhstan | 0.8-2.8, 1-4-10 | 1.1-1.5, 3-5-7 |  |
| 11-13 18:00 | Friendlies | Jordan v Indonesia | 1.4-1.6, 5-4-6 | 2.1-0.9, 7-4-4 |  |
| 11-13 19:00 | Africa Cup of Nations Qualification Grp. K | Mali v Rwanda | 1.3-0.8, 6-6-3 | 1.0-1.1, 6-2-7 |  |
| 11-13 19:00 | CONCACAF Nations League B Grp. 2 | Bermuda v Saint Lucia | 1.3-2.7, 3-1-11 | 1.3-2.4, 7-0-8 | gap → Saint Lucia |
| 11-13 19:45 | UEFA Nations League A Grp. 2 | Netherlands v Greece | 2.1-1.0, 8-6-1 | 1.4-1.3, 5-5-5 | dom Netherlands |
| 11-13 19:45 | UEFA Nations League A Grp. 2 | Serbia v Germany | 1.0-2.0, 5-0-10 | 2.3-0.8, 10-3-2 | gap → Germany |
| 11-13 19:45 | UEFA Nations League B Grp. 1 | Scotland v North Macedonia | 1.5-1.3, 7-1-7 | 0.6-1.9, 2-5-8 | gap → Scotland |
| 11-13 19:45 | UEFA Nations League B Grp. 1 | Slovenia v Switzerland | 1.0-1.2, 4-6-5 | 2.0-0.9, 8-5-2 | gap → Switzerland |
| 11-13 19:45 | UEFA Nations League C Grp. 3 | Slovakia v Faroe Islands | 1.6-1.2, 9-2-4 | 1.3-0.9, 7-4-4 |  |
| 11-13 19:45 | UEFA Nations League C Grp. 4 | Bulgaria v Iceland | 1.3-2.2, 4-2-9 | 1.5-1.5, 4-5-6 |  |
| 11-13 19:45 | UEFA Nations League C Grp. 4 | Luxembourg v Estonia | 0.3-1.7, 2-1-12 | 0.8-1.3, 4-6-5 | gap → Estonia |
| 11-13 19:45 | UEFA Nations League D Grp. 1 | Andorra v Gibraltar | 0.4-1.6, 1-4-10 | 0.9-2.0, 3-3-9 |  |
| 11-13 19:45 | UEFA Nations League D Grp. 2 | Liechtenstein v Azerbaijan | 0.2-2.9, 1-1-13 | 1.1-1.6, 4-4-7 | gap → Azerbaijan |
| 11-13 20:00 | Africa Cup of Nations Qualification Grp. A | Morocco v Niger | 2.1-0.7, 9-5-1 | 1.1-1.5, 5-4-6 | gap → Morocco · dom Morocco |
| 11-13 20:00 | Africa Cup of Nations Qualification Grp. B | Egypt v Malawi | 1.5-0.9, 5-6-4 | 1.0-0.9, 5-4-6 |  |
| 11-13 20:00 | CONCACAF Nations League B Grp. 1 | Puerto Rico v Dominica | 1.5-1.4, 7-2-6 | 0.7-2.2, 2-5-8 | gap → Puerto Rico |
| 11-13 20:00 | CONCACAF Nations League B Grp. 3 | Grenada v St. Kitts and Nevis | 1.5-2.3, 6-1-8 | n/a |  |
| 11-13 23:00 | CONCACAF Nations League Play-In | Saint Martin v El Salvador | 2.4-1.5, 8-0-7 | 0.6-1.7, 3-3-9 | gap → Saint Martin |
| 11-13 23:00 | Friendlies | Argentina v Uruguay | 3.1-0.5, 14-0-1 | 1.5-1.0, 6-6-3 | gap → Argentina · dom Argentina |
| 11-14 00:00 | CONCACAF Nations League Play-In | Montserrat v Nicaragua | 1.2-1.5, 6-0-8 | 0.7-2.4, 2-2-11 | gap → Montserrat |
| 11-14 00:00 | Friendlies | Colombia v Chile | 1.3-0.7, 8-4-3 | 1.2-1.5, 6-2-7 |  |
| 11-14 00:00 | Friendlies | Ecuador v Costa Rica | 0.9-0.9, 4-8-3 | 1.4-1.8, 3-6-6 |  |
| 11-14 01:00 | Friendlies | Peru v Bolivia | 0.7-1.7, 1-5-9 | 0.6-2.1, 4-1-10 |  |
| 11-14 02:00 | CONCACAF Nations League A Championship Playoff | Guatemala v Canada | 1.3-1.9, 4-4-7 | 1.3-0.7, 6-6-3 |  |
| 11-14 06:00 | Friendlies | Bahrain v Yemen | 0.7-2.0, 2-1-12 | 2.3-1.3, 6-4-5 | gap → Yemen |
| 11-14 10:15 | Friendlies | Japan v Brazil | 1.7-0.9, 9-4-2 | 2.4-1.1, 9-3-3 |  |
| 11-14 12:00 | 1. Divisjon Qualification | Kjelsås v Bjarg | n/a | n/a |  |
| 11-14 12:00 | Friendlies | China v Malaysia | 0.8-1.4, 5-2-8 | 1.9-0.6, 11-1-3 | gap → Malaysia |
| 11-14 14:00 | UEFA Nations League B Grp. 3 | Kosovo v Israel | 1.4-1.1, 7-4-4 | 1.5-1.9, 5-4-6 |  |
| 11-14 15:00 | Friendlies | Palestine v Iran | 1.3-0.9, 5-7-3 | 1.4-0.9, 5-5-5 |  |
| 11-14 16:00 | Africa Cup of Nations Qualification Grp. H | Uganda v Botswana | 1.3-1.3, 6-4-5 | 0.9-1.8, 2-5-8 | gap → Uganda |
| 11-14 17:00 | UEFA Nations League A Grp. 4 | Norway v Wales | 1.9-1.6, 7-2-6 | 1.3-1.5, 4-3-8 |  |
| 11-14 17:00 | UEFA Nations League B Grp. 2 | Georgia v Hungary | 1.0-1.4, 3-5-7 | 1.5-1.0, 8-4-3 | gap → Hungary |
| 11-14 19:00 | Africa Cup of Nations Qualification Grp. B | Angola v South Sudan | 1.3-1.1, 4-7-4 | 0.7-1.9, 2-3-10 |  |
| 11-14 19:00 | Africa Cup of Nations Qualification Grp. I | Algeria v Togo | 1.9-1.1, 9-3-3 | 1.1-1.0, 5-4-6 | gap → Algeria |
| 11-14 19:00 | CONCACAF Nations League B Grp. 4 | Sint Maarten v French Guiana | 1.1-2.3, 5-2-7 | 1.2-1.3, 3-2-5 |  |
| 11-14 19:45 | UEFA Nations League A Grp. 4 | Portugal v Denmark | 2.1-0.8, 10-3-2 | 2.4-1.1, 8-4-3 |  |
| 11-14 19:45 | UEFA Nations League B Grp. 2 | Northern Ireland v Ukraine | 1.0-0.8, 7-3-5 | 1.3-1.5, 7-2-6 |  |
| 11-14 19:45 | UEFA Nations League B Grp. 3 | Austria v Ireland | 2.3-1.1, 8-4-3 | n/a |  |
| 11-14 19:45 | UEFA Nations League B Grp. 4 | Romania v Poland | 1.4-1.9, 5-2-8 | 1.7-1.3, 6-4-5 |  |
| 11-14 19:45 | UEFA Nations League B Grp. 4 | Sweden v Bosnia and Herzegovina | 1.7-1.8, 6-4-5 | 1.5-1.1, 5-8-2 |  |
| 11-14 21:30 | CONCACAF Nations League A Championship Playoff | Haiti v USA | 1.5-1.3, 7-1-7 | 2.4-1.6, 10-0-5 |  |
| 11-15 00:00 | CONCACAF Nations League B Grp. 4 | Saint Vincent and The Grenadines v Belize | n/a | 1.3-2.1, 5-1-9 |  |
| 11-15 01:00 | CONCACAF Nations League A Championship Playoff | Jamaica v Mexico | 1.1-0.8, 7-3-5 | 1.7-0.8, 8-4-3 |  |
| 11-15 03:00 | Friendlies | New Zealand v India | 1.1-1.9, 2-4-9 | 0.7-1.7, 1-5-9 |  |
| 11-15 12:00 | Friendlies | Kyrgyzstan v Vietnam | 1.5-1.6, 4-4-7 | 2.5-0.5, 11-2-2 | gap → Vietnam |
| 11-15 14:00 | UEFA Nations League C Grp. 2 | Cyprus v Montenegro | 1.4-1.3, 5-4-6 | 1.5-1.7, 7-3-5 |  |
| 11-15 14:00 | UEFA Nations League C Grp. 2 | Latvia v Armenia | 0.5-1.5, 0-6-9 | 0.9-2.3, 2-4-9 |  |
| 11-15 17:00 | UEFA Nations League C Grp. 1 | Belarus v Albania | 1.3-1.8, 5-4-6 | 1.2-0.9, 8-1-6 |  |
| 11-15 17:00 | UEFA Nations League C Grp. 1 | Finland v San Marino | 1.5-1.3, 6-2-7 | 0.4-3.8, 0-1-14 | gap → Finland |
| 11-15 19:45 | UEFA Nations League A Grp. 1 | Belgium v Italy | 2.7-1.0, 9-3-3 | 2.3-1.0, 11-2-2 |  |
| 11-15 19:45 | UEFA Nations League A Grp. 1 | France v Turkiye | 2.3-1.1, 11-1-3 | n/a |  |
| 11-15 19:45 | UEFA Nations League A Grp. 3 | Croatia v Czechia | 1.6-2.1, 8-0-7 | 1.5-1.6, 4-4-7 |  |
| 11-15 19:45 | UEFA Nations League A Grp. 3 | Spain v England | 2.0-0.5, 12-3-0 | 2.5-1.1, 11-1-3 |  |
| 11-15 23:00 | CONCACAF Nations League A Championship Playoff | Panama v Curacao | 1.3-1.5, 4-6-5 | n/a |  |
| 11-16 13:00 | Africa Cup of Nations Qualification Grp. E | Zimbabwe v Equatorial Guinea | 1.1-1.3, 4-3-8 | 0.7-1.5, 3-3-9 |  |
| 11-16 13:00 | Africa Cup of Nations Qualification Grp. G | Namibia v Cameroon | 0.5-1.5, 3-4-8 | 1.2-0.7, 8-3-4 | gap → Cameroon |
| 11-16 13:00 | Africa Cup of Nations Qualification Grp. J | Sudan v Senegal | 0.5-1.6, 3-2-10 | 1.7-1.2, 8-2-5 | gap → Senegal |
| 11-16 15:00 | UEFA Nations League C Grp. 3 | Faroe Islands v Moldova | 1.3-0.9, 7-4-4 | 0.8-2.8, 1-4-10 | gap → Faroe Islands |
| 11-16 15:00 | UEFA Nations League C Grp. 3 | Kazakhstan v Slovakia | 1.1-1.5, 3-5-7 | 1.6-1.2, 9-2-4 | gap → Slovakia |
| 11-16 16:00 | Africa Cup of Nations Qualification Grp. F | Central African Republic v Benin | 0.5-2.3, 2-2-11 | 0.9-1.7, 6-2-7 | gap → Benin |
| 11-16 17:00 | Africa Cup of Nations Qualification Grp. D | Eritrea v Guinea | n/a | 1.0-0.8, 5-5-5 |  |
| 11-16 17:00 | UEFA Nations League C Grp. 4 | Estonia v Bulgaria | 0.8-1.3, 4-6-5 | 1.3-2.2, 4-2-9 |  |
| 11-16 17:00 | UEFA Nations League C Grp. 4 | Iceland v Luxembourg | 1.5-1.5, 4-5-6 | 0.3-1.7, 2-1-12 |  |
| 11-16 17:00 | UEFA Nations League D Grp. 2 | Lithuania v Liechtenstein | 0.9-1.5, 3-4-8 | 0.2-2.9, 1-1-13 |  |
| 11-16 18:00 | Africa Cup of Nations Qualification Grp. C | Somalia v Ghana | 0.5-1.5, 1-5-9 | 0.9-1.5, 4-2-9 |  |
| 11-16 18:00 | Friendlies | Andorra v Azerbaijan | 0.4-1.6, 1-4-10 | 1.1-1.6, 4-4-7 |  |
| 11-16 19:00 | CONCACAF Nations League B Grp. 1 | Guyana v Puerto Rico | 2.9-1.3, 12-0-3 | 1.5-1.4, 7-2-6 | gap → Guyana |
| 11-16 19:00 | CONCACAF Nations League B Grp. 2 | Guadeloupe v Bermuda | 1.3-1.4, 6-2-7 | 1.3-2.7, 3-1-11 |  |
| 11-16 19:45 | UEFA Nations League A Grp. 2 | Germany v Netherlands | 2.3-0.8, 10-3-2 | 2.1-1.0, 8-6-1 | dom Netherlands |
| 11-16 19:45 | UEFA Nations League A Grp. 2 | Greece v Serbia | 1.4-1.3, 5-5-5 | 1.0-2.0, 5-0-10 |  |
| 11-16 19:45 | UEFA Nations League B Grp. 1 | North Macedonia v Slovenia | 0.6-1.9, 2-5-8 | 1.0-1.2, 4-6-5 |  |
| 11-16 19:45 | UEFA Nations League B Grp. 1 | Switzerland v Scotland | 2.0-0.9, 8-5-2 | 1.5-1.3, 7-1-7 |  |
| 11-16 19:45 | UEFA Nations League D Grp. 1 | Gibraltar v Malta | 0.9-2.0, 3-3-9 | 1.1-1.8, 6-3-6 |  |
| 11-16 20:00 | CONCACAF Nations League B Grp. 3 | Cuba v Grenada | 1.4-1.7, 5-4-6 | 1.5-2.3, 6-1-8 |  |
| 11-17 00:00 | CONCACAF Nations League Play-In | Martinique v Aruba | 0.8-1.3, 2-6-7 | 1.7-1.9, 7-2-6 | gap → Aruba |
| 11-17 00:00 | CONCACAF Nations League Play-In | Trinidad and Tobago v Antigua and Barbuda | 0.9-2.0, 1-6-8 | 0.9-1.7, 3-2-10 |  |
| 11-17 01:00 | CONCACAF Nations League A Championship Playoff | Canada v Guatemala | 1.3-0.7, 6-6-3 | 1.3-1.9, 4-4-7 |  |
| 11-17 06:00 | Friendlies | Malaysia v Yemen | 1.9-0.6, 11-1-3 | 2.3-1.3, 6-4-5 | gap → Malaysia |
| 11-17 10:00 | Friendlies | Singapore v Brazil | 1.4-1.5, 7-3-5 | 2.4-1.1, 9-3-3 |  |
| 11-17 12:00 | Friendlies | China v Bahrain | 0.8-1.4, 5-2-8 | 0.7-2.0, 2-1-12 |  |
| 11-17 13:00 | Africa Cup of Nations Qualification Grp. A | Lesotho v Gabon | 0.7-1.6, 4-4-7 | 1.8-1.7, 6-2-7 |  |
| 11-17 13:00 | Africa Cup of Nations Qualification Grp. B | Malawi v Egypt | 1.0-0.9, 5-4-6 | 1.5-0.9, 5-6-4 |  |
| 11-17 13:00 | Africa Cup of Nations Qualification Grp. B | South Sudan v Angola | 0.7-1.9, 2-3-10 | 1.3-1.1, 4-7-4 |  |
| 11-17 13:00 | Africa Cup of Nations Qualification Grp. I | Burundi v Zambia | 1.1-1.1, 4-3-8 | 0.8-1.7, 5-2-8 |  |
| 11-17 13:00 | Africa Cup of Nations Qualification Grp. J | Ethiopia v Mozambique | 1.1-1.3, 6-1-8 | 1.1-1.9, 4-2-9 |  |
| 11-17 13:00 | Africa Cup of Nations Qualification Grp. L | Tanzania v Nigeria | 0.9-1.3, 1-5-9 | 1.9-1.1, 8-5-2 | gap → Nigeria |
| 11-17 13:00 | Friendlies | Kuwait v Honduras | 1.2-2.1, 2-4-9 | 1.0-1.0, 4-6-5 |  |
| 11-17 13:10 | Friendlies | Japan v Paraguay | 1.7-0.9, 9-4-2 | 1.2-1.0, 7-3-5 |  |
| 11-17 14:00 | Friendlies | Qatar v South Korea | 0.7-1.3, 3-6-6 | 1.3-1.1, 8-1-6 |  |
| 11-17 15:30 | Friendlies | Saudi Arabia v Uzbekistan | 1.1-1.0, 6-4-5 | 1.3-1.6, 5-3-7 |  |
| 11-17 16:00 | Africa Cup of Nations Qualification Grp. C | Gambia v Ivory Coast | 2.2-1.6, 7-3-5 | 1.7-0.8, 10-1-4 |  |
| 11-17 16:00 | Africa Cup of Nations Qualification Grp. D | Kenya v South Africa | 1.3-1.6, 4-6-5 | 1.3-0.9, 7-3-5 |  |
| 11-17 16:00 | Africa Cup of Nations Qualification Grp. E | Sierra Leone v DR Congo | 1.1-1.3, 5-3-7 | 1.2-0.9, 6-4-5 |  |
| 11-17 16:00 | Africa Cup of Nations Qualification Grp. H | Libya v Tunisia | 0.9-0.9, 4-8-3 | 1.2-1.9, 3-6-6 |  |
| 11-17 16:00 | Africa Cup of Nations Qualification Grp. I | Togo v Algeria | 1.1-1.0, 5-4-6 | 1.9-1.1, 9-3-3 | gap → Algeria |
| 11-17 16:00 | Africa Cup of Nations Qualification Grp. L | Guinea-Bissau v Madagascar | 0.9-1.3, 3-4-8 | 1.7-1.8, 6-2-7 |  |
| 11-17 16:00 | Friendlies | Jordan v Australia | 1.4-1.6, 5-4-6 | 1.2-1.2, 5-4-6 |  |
| 11-17 16:10 | Friendlies | UAE v Syria | n/a | 1.7-1.1, 7-4-4 |  |
| 11-17 17:00 | Friendlies | Russia v Venezuela | 2.3-0.7, 9-4-2 | 1.0-1.3, 5-3-7 | gap → Russia |
| 11-17 19:00 | Africa Cup of Nations Qualification Grp. F | Mauritania v Burkina Faso | 0.7-1.2, 3-5-7 | 1.6-1.5, 8-3-4 | gap → Burkina Faso |
| 11-17 19:00 | Africa Cup of Nations Qualification Grp. G | Congo v Comoros | 0.6-2.0, 1-4-8 | 1.0-1.3, 4-4-7 |  |
| 11-17 19:00 | Africa Cup of Nations Qualification Grp. H | Botswana v Uganda | 0.9-1.8, 2-5-8 | 1.3-1.3, 6-4-5 | gap → Uganda |
| 11-17 19:00 | Africa Cup of Nations Qualification Grp. K | Liberia v Cape Verde | 1.1-1.7, 4-3-8 | 1.3-1.5, 3-7-5 |  |
| 11-17 19:00 | Africa Cup of Nations Qualification Grp. K | Rwanda v Mali | 1.0-1.1, 6-2-7 | 1.3-0.8, 6-6-3 |  |
| 11-17 19:00 | CONCACAF Nations League B Grp. 1 | Dominica v Cayman Islands | 0.7-2.2, 2-5-8 | 0.7-1.8, 3-3-9 |  |
| 11-17 19:00 | CONCACAF Nations League B Grp. 2 | Saint Lucia v Barbados | 1.3-2.4, 7-0-8 | 1.9-1.9, 5-4-6 |  |
| 11-17 19:00 | CONCACAF Nations League B Grp. 4 | Belize v Sint Maarten | 1.3-2.1, 5-1-9 | 1.1-2.3, 5-2-7 |  |
| 11-17 19:45 | UEFA Nations League A Grp. 4 | Denmark v Norway | 2.4-1.1, 8-4-3 | 1.9-1.6, 7-2-6 |  |
| 11-17 19:45 | UEFA Nations League A Grp. 4 | Wales v Portugal | 1.3-1.5, 4-3-8 | 2.1-0.8, 10-3-2 | gap → Portugal |
| 11-17 19:45 | UEFA Nations League B Grp. 2 | Hungary v Northern Ireland | 1.5-1.0, 8-4-3 | 1.0-0.8, 7-3-5 |  |
| 11-17 19:45 | UEFA Nations League B Grp. 2 | Ukraine v Georgia | 1.3-1.5, 7-2-6 | 1.0-1.4, 3-5-7 |  |
| 11-17 19:45 | UEFA Nations League B Grp. 3 | Ireland v Kosovo | n/a | 1.4-1.1, 7-4-4 |  |
| 11-17 19:45 | UEFA Nations League B Grp. 3 | Israel v Austria | 1.5-1.9, 5-4-6 | 2.3-1.1, 8-4-3 |  |
| 11-17 19:45 | UEFA Nations League B Grp. 4 | Bosnia and Herzegovina v Romania | 1.5-1.1, 5-8-2 | 1.4-1.9, 5-2-8 |  |
| 11-17 19:45 | UEFA Nations League B Grp. 4 | Poland v Sweden | 1.7-1.3, 6-4-5 | 1.7-1.8, 6-4-5 |  |
| 11-17 20:00 | Africa Cup of Nations Qualification Grp. A | Niger v Morocco | 1.1-1.5, 5-4-6 | 2.1-0.7, 9-5-1 | gap → Morocco · dom Morocco |
| 11-17 20:00 | CONCACAF Nations League B Grp. 3 | St. Kitts and Nevis v Bonaire | n/a | 1.1-2.1, 3-0-12 |  |
| 11-17 21:00 | Friendlies | Argentina v Costa Rica | 3.1-0.5, 14-0-1 | 1.4-1.8, 3-6-6 | gap → Argentina · dom Argentina |
| 11-17 23:00 | Friendlies | Chile v Colombia | 1.2-1.5, 6-2-7 | 1.3-0.7, 8-4-3 |  |
| 11-17 23:00 | Friendlies | Ecuador v Bolivia | 0.9-0.9, 4-8-3 | 0.6-2.1, 4-1-10 |  |
| 11-17 23:30 | Friendlies | Uruguay v Dominican Republic | 1.5-1.0, 6-6-3 | 1.5-1.6, 5-4-6 |  |
| 11-18 00:00 | CONCACAF Nations League A Championship Playoff | USA v Haiti | 2.4-1.6, 10-0-5 | 1.5-1.3, 7-1-7 |  |
| 11-18 00:00 | CONCACAF Nations League B Grp. 4 | French Guiana v Saint Vincent and The Grenadines | 1.2-1.3, 3-2-5 | n/a |  |
| 11-18 01:00 | CONCACAF Nations League Play-In | El Salvador v Saint Martin | 0.6-1.7, 3-3-9 | 2.4-1.5, 8-0-7 | gap → Saint Martin |
| 11-18 02:30 | CONCACAF Nations League A Championship Playoff | Mexico v Jamaica | 1.7-0.8, 8-4-3 | 1.1-0.8, 7-3-5 |  |
| 11-18 03:00 | CONCACAF Nations League Play-In | Nicaragua v Montserrat | 0.7-2.4, 2-2-11 | 1.2-1.5, 6-0-8 | gap → Montserrat |

**Rules for this window (from the competition table above):**
- AFCON qualifiers are UNDERS games: O2.5 only 39%, draws 25%. Prefer Under 2.5, or the favourite's Double Chance.
- CONCACAF Nations League is a GOALS competition: O2.5 63%, and the better-form side wins 73%.
- UEFA Nations League favourites win only 65% (draws 25%). Prefer Match O1.5 or the favourite's team Over 0.5 to 1X2.
- In friendlies big nations experiment: the better-form side still wins 74%, but treat lineups as unknown until announced.
- After the break: the first club weekend is a rotation weekend. Players coming back from South America, Africa and Asia arrive late.
- ⚠️ The form gap does not adjust for opponent strength. Small nations with soft schedules (Aruba, Saint Martin, Montserrat, Puerto Rico, Malta) can look stronger than they are. Use flags for big-nation-v-minnow games, and run the full TEAM.md check 1–2 days before each matchday.
