# CONSISTENT_CLUBS.md: consistent clubs worldwide, found by data (13 Nov 2026)

Bayo: 'find them yourself; higher or lower leagues; winning, scoring, conceding, corners.' Built by `consistent_world.py`.
469 clubs in 38 leagues with 3 complete recent seasons. **Score = the club's WORST of its last 3 seasons** (good every year, not once).

## Q4: is the trait real? (does one season predict the next, all clubs, all seasons)

| Trait | Pairs | Season-to-season correlation | Top 10% this season | Same clubs NEXT season | League average |
|---|---|---|---|---|---|
| win % | 7,201 | +0.60 | 66% | 59% | 37% |
| unbeaten % | 7,201 | +0.52 | 87% | 79% | 63% |
| scored % | 7,201 | +0.45 | 91% | 84% | 73% |
| scored 2+ % | 7,201 | +0.56 | 65% | 56% | 40% |
| clean sheet % | 7,201 | +0.39 | 49% | 37% | 29% |
| conceded 0-1 % | 7,201 | +0.46 | 83% | 74% | 64% |
| over 2.5 % | 7,201 | +0.40 | 70% | 58% | 55% |
| under 2.5 % | 7,201 | +0.40 | 70% | 59% | 55% |
| BTTS % | 7,201 | +0.25 | 70% | 56% | 55% |
| conceded 1+ % | 7,201 | +0.39 | 86% | 77% | 74% |
| corners won 5+ % | 3,072 | +0.50 | 74% | 65% | 53% |
| corners conceded 0-3 % | 3,072 | +0.54 | 57% | 49% | 35% |

Read it: a trait is real when the same clubs stay well above the league average next season.
- **REAL, lasting traits:** winning (top clubs 66% → still 59% next season v 37% average), scoring 2+, corners won, corners conceded (few), clean sheets (weaker but real).
- **Mostly LUCK:** Over 2.5 (top clubs 70% → 58% next season v 55% average), BTTS (70% → 56% v 55%), Under 2.5. A club that was "always Over 2.5" last season is almost average the next. Build on wins, scoring and corners, not on match-goal streaks.
- Caveat: these lists show who is consistent, not whether the odds already include it (for wins and goals they mostly do: lessons 21–26). Corners have no odds in our data; that market may be the least efficient.
- Leagues not yet included: Saudi, Korea, Croatia, Serbia, Czechia, Ukraine, Australia (no complete 3-season block passed the filter), plus South America/Asia/Africa from BetExplorer (collecting).

## win % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| PSV Eindhoven | Netherlands Eredivisie | 74% |
| Sp Lisbon | Portugal Primeira | 74% |
| Galatasaray | Turkey Super Lig | 71% |
| Barcelona | Spain La Liga | 68% |
| Real Madrid | Spain La Liga | 68% |
| Celtic | Scotland Prem | 68% |
| Benfica | Portugal Primeira | 68% |
| Bayern Munich | Germany Bundesliga | 68% |
| Porto | Portugal Primeira | 65% |
| Paris SG | France Ligue 1 | 65% |
| Inter | Italy Serie A | 63% |
| Fenerbahce | Turkey Super Lig | 62% |
| St. Gilloise | Belgium Pro League | 60% |
| FC Shakhtar Donetsk | Ukraine Premier League | 60% |
| Bodo/Glimt | Norway Eliteserien | 60% |

## unbeaten % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Sp Lisbon | Portugal Primeira | 94% |
| Fenerbahce | Turkey Super Lig | 89% |
| Benfica | Portugal Primeira | 88% |
| Inter | Italy Serie A | 87% |
| Arsenal | England PL | 87% |
| FC Shakhtar Donetsk | Ukraine Premier League | 87% |
| Galatasaray | Turkey Super Lig | 85% |
| PSV Eindhoven | Netherlands Eredivisie | 85% |
| St. Gilloise | Belgium Pro League | 85% |
| Bodo/Glimt | Norway Eliteserien | 85% |
| Real Madrid | Spain La Liga | 84% |
| Barcelona | Spain La Liga | 84% |
| Viking | Norway Eliteserien | 83% |
| Paris SG | France Ligue 1 | 82% |
| Juventus | Italy Serie A | 82% |

## scored % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Barcelona | Spain La Liga | 95% |
| Sp Lisbon | Portugal Primeira | 94% |
| PSV Eindhoven | Netherlands Eredivisie | 94% |
| Viking | Norway Eliteserien | 93% |
| Bayern Munich | Germany Bundesliga | 91% |
| Paris SG | France Ligue 1 | 91% |
| Benfica | Portugal Primeira | 91% |
| Club Brugge | Belgium Pro League | 90% |
| Beijing Guoan | China Super League | 90% |
| Real Madrid | Spain La Liga | 89% |
| Inter | Italy Serie A | 89% |
| Liverpool | England PL | 89% |
| Ilves | Finland Veikkausliiga | 89% |
| Bodo/Glimt | Norway Eliteserien | 88% |
| Fenerbahce | Turkey Super Lig | 88% |

## scored 2+ % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| PSV Eindhoven | Netherlands Eredivisie | 82% |
| Bayern Munich | Germany Bundesliga | 79% |
| Sp Lisbon | Portugal Primeira | 71% |
| Fenerbahce | Turkey Super Lig | 68% |
| Inter Miami | USA MLS | 68% |
| Real Madrid | Spain La Liga | 66% |
| Barcelona | Spain La Liga | 66% |
| Midtjylland | Denmark Superliga | 66% |
| Galatasaray | Turkey Super Lig | 65% |
| Benfica | Portugal Primeira | 65% |
| Inter | Italy Serie A | 63% |
| Feyenoord | Netherlands Eredivisie | 62% |
| Ajax | Netherlands Eredivisie | 62% |
| Porto | Portugal Primeira | 62% |
| Celtic | Scotland Prem | 61% |

## clean sheet % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Sp Lisbon | Portugal Primeira | 44% |
| Hammarby | Sweden Allsvenskan | 43% |
| Union de Santa Fe | Argentina Copa De La Liga Profesional | 43% |
| Newells Old Boys | Argentina Copa De La Liga Profesional | 43% |
| Inter | Italy Serie A | 42% |
| Juventus | Italy Serie A | 42% |
| AEK | Greece Super League | 42% |
| Benfica | Portugal Primeira | 41% |
| Boca Juniors | Argentina Liga Profesional | 41% |
| River Plate | Argentina Liga Profesional | 41% |
| Bodo/Glimt | Norway Eliteserien | 40% |
| FC Shakhtar Donetsk | Ukraine Premier League | 40% |
| Kashima Antlers | Japan J1 League | 39% |
| Palmeiras | Brazil Serie A | 39% |
| Porto | Portugal Primeira | 38% |

## conceded 0-1 % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Zenit | Russia Premier League | 83% |
| San Lorenzo | Argentina Liga Profesional | 81% |
| Galatasaray | Turkey Super Lig | 81% |
| FC Shakhtar Donetsk | Ukraine Premier League | 80% |
| Porto | Portugal Primeira | 79% |
| Palmeiras | Brazil Serie A | 79% |
| Velez Sarsfield | Argentina Copa De La Liga Profesional | 79% |
| Boca Juniors | Argentina Liga Profesional | 78% |
| River Plate | Argentina Liga Profesional | 77% |
| Kolos Kovalivka | Ukraine Premier League | 77% |
| FK Polissya Zhytomyr | Ukraine Premier League | 77% |
| Benfica | Portugal Primeira | 76% |
| Juventus | Italy Serie A | 76% |
| Arsenal | England PL | 76% |
| Vissel Kobe | Japan J1 League | 76% |

## over 2.5 % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Bayern Munich | Germany Bundesliga | 76% |
| Inter Miami | USA MLS | 76% |
| PSV Eindhoven | Netherlands Eredivisie | 71% |
| Stuttgart | Germany Bundesliga | 71% |
| Karlsruhe | Germany 2. Bundesliga | 71% |
| Zhejiang Professional | China Super League | 70% |
| Celtic | Scotland Prem | 68% |
| Sp Lisbon | Portugal Primeira | 68% |
| Sporting Kansas City | USA MLS | 68% |
| Los Angeles Galaxy | USA MLS | 68% |
| Freiburg | Germany Bundesliga | 65% |
| Fenerbahce | Turkey Super Lig | 65% |
| Shanghai Port | China Super League | 63% |
| Tottenham | England PL | 63% |
| Galatasaray | Turkey Super Lig | 63% |

## under 2.5 % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Huracan | Argentina Liga Profesional | 78% |
| San Lorenzo | Argentina Liga Profesional | 75% |
| Sarmiento Junin | Argentina Liga Profesional | 75% |
| Kolos Kovalivka | Ukraine Premier League | 73% |
| Newells Old Boys | Argentina Liga Profesional | 70% |
| Platense | Argentina Liga Profesional | 67% |
| Union de Santa Fe | Argentina Liga Profesional | 67% |
| Independiente | Argentina Liga Profesional | 67% |
| Tigre | Argentina Copa De La Liga Profesional | 64% |
| Velez Sarsfield | Argentina Liga Profesional | 64% |
| Kashiwa Reysol | Japan J1 League | 63% |
| Belgrano | Argentina Liga Profesional | 63% |
| Tigre | Argentina Liga Profesional | 63% |
| Argentinos Jrs | Argentina Liga Profesional | 63% |
| Gimnasia L.P. | Argentina Liga Profesional | 63% |

## BTTS % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Inter Miami | USA MLS | 72% |
| Rodez | France Ligue 2 | 68% |
| Paderborn | Germany 2. Bundesliga | 68% |
| Barnsley | England L1 | 67% |
| Dynamo Moscow | Russia Premier League | 67% |
| Viking | Norway Eliteserien | 67% |
| San Jose Earthquakes | USA MLS | 65% |
| Hoffenheim | Germany Bundesliga | 65% |
| Strasbourg | France Ligue 1 | 65% |
| Ein Frankfurt | Germany Bundesliga | 65% |
| Los Angeles Galaxy | USA MLS | 65% |
| Sporting Kansas City | USA MLS | 65% |
| Chicago Fire | USA MLS | 65% |
| Lokomotiv Moscow | Russia Premier League | 63% |
| Zhejiang Professional | China Super League | 63% |

## conceded 1+ % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Sporting Kansas City | USA MLS | 88% |
| Atlanta Utd | USA MLS | 87% |
| Shonan Bellmare | Japan J1 League | 84% |
| Wuhan Three Towns | China Super League | 83% |
| Kristiansund | Norway Eliteserien | 83% |
| Qingdao Hainiu | China Super League | 83% |
| Wealdstone | England National | 83% |
| Wolfsburg | Germany Bundesliga | 82% |
| Zwolle | Netherlands Eredivisie | 82% |
| Heracles | Netherlands Eredivisie | 82% |
| DC United | USA MLS | 82% |
| Panserraikos | Greece Super League | 82% |
| West Ham | England PL | 82% |
| Portland Timbers | USA MLS | 82% |
| Grasshoppers | Switzerland Super League | 82% |

## corners won 5+ % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Rangers | Scotland Prem | 79% |
| PSV Eindhoven | Netherlands Eredivisie | 76% |
| Olympiakos | Greece Super League | 71% |
| Feyenoord | Netherlands Eredivisie | 71% |
| Celtic | Scotland Prem | 68% |
| Sp Lisbon | Portugal Primeira | 68% |
| Benfica | Portugal Primeira | 68% |
| Sp Braga | Portugal Primeira | 68% |
| Club Brugge | Belgium Pro League | 68% |
| St. Gilloise | Belgium Pro League | 68% |
| Liverpool | England PL | 66% |
| Fenerbahce | Turkey Super Lig | 66% |
| Barcelona | Spain La Liga | 66% |
| Hannover | Germany 2. Bundesliga | 65% |
| Bayern Munich | Germany Bundesliga | 65% |

## corners conceded 0-3 % (worst of last 3 seasons)

| Club | League | Worst season |
|---|---|---|
| Olympiakos | Greece Super League | 72% |
| Sp Lisbon | Portugal Primeira | 62% |
| Arsenal | England PL | 61% |
| Panathinaikos | Greece Super League | 59% |
| Benfica | Portugal Primeira | 59% |
| Porto | Portugal Primeira | 59% |
| Leverkusen | Germany Bundesliga | 56% |
| Feyenoord | Netherlands Eredivisie | 56% |
| AEK | Greece Super League | 56% |
| Bayern Munich | Germany Bundesliga | 50% |
| Galatasaray | Turkey Super Lig | 49% |
| Celtic | Scotland Prem | 47% |
| Inter | Italy Serie A | 47% |
| Club Brugge | Belgium Pro League | 45% |
| Man City | England PL | 45% |

