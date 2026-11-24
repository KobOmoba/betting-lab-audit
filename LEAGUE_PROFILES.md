# LEAGUE_PROFILES.md: consistency by league (Bayo, 7 Nov: "use the same analysis on all leagues")

Built by `league_profiles.py` from data2/ (last 2 seasons per league). Re-run weekly.
- **Fav win %:** how often a favourite priced under 1.6 (average odds) wins.
- **Steady:** scored ≥90% of games and ≥1.8 points per game both home and away.
- **Home-only:** home ppg − away ppg ≥ 0.8.
- **Upside-down:** away ppg > home ppg + 0.3.
- **Coin-flip share:** % of teams on 1.0–1.4 ppg.

| League | Games | Goals/g | O1.5 % | O2.5 % | BTTS % | Home win % | Fav<1.6 win % | Coin-flip teams | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| Argentina Liga Profesional | 991 | 2.06 | 63% | 35% | 43% | 41% | 64% | 41% | UNDERS league; AVOID 1X2 favourites; no steady team |
| Austria Bundesliga | 258 | 2.82 | 80% | 54% | 55% | 44% | 71% | 58% | normal goals; favourites ok; no steady team |
| Belgium Pro League | 401 | 2.80 | 78% | 53% | 53% | 43% | 72% | 38% | normal goals; favourites ok; only Club Brugge steady |
| Brazil Serie A | 718 | 2.59 | 75% | 48% | 53% | 50% | 70% | 50% | normal goals; favourites ok; strong home edge; no steady team |
| China Super League | 472 | 3.18 | 82% | 60% | 63% | 45% | 68% | 39% | GOALS league; favourites ok; only Shanghai Port steady |
| Denmark Superliga | 270 | 3.09 | 83% | 59% | 60% | 43% | 59% | 42% | GOALS league; AVOID 1X2 favourites; no steady team |
| England Championship | 720 | 2.68 | 77% | 53% | 58% | 42% | 63% | 58% | normal goals; AVOID 1X2 favourites; no steady team |
| England L1 | 710 | 2.67 | 74% | 51% | 54% | 45% | 73% | 42% | normal goals; favourites ok; no steady team |
| England L2 | 716 | 2.60 | 73% | 48% | 54% | 43% | 57% | 42% | normal goals; AVOID 1X2 favourites; no steady team |
| England National | 741 | 2.98 | 81% | 58% | 58% | 44% | 75% | 43% | GOALS league; favourites ok |
| England PL | 470 | 2.74 | 78% | 53% | 54% | 42% | 70% | 45% | normal goals; favourites ok; only Arsenal steady |
| Finland Veikkausliiga | 353 | 2.93 | 77% | 55% | 57% | 43% | 67% | 36% | normal goals; AVOID 1X2 favourites; no steady team |
| France Ligue 1 | 387 | 2.87 | 74% | 54% | 53% | 47% | 72% | 33% | normal goals; favourites ok; only Paris SG steady |
| France Ligue 2 | 404 | 2.58 | 69% | 48% | 53% | 37% | 55% | 33% | normal goals; AVOID 1X2 favourites; no steady team |
| Germany 2. Bundesliga | 396 | 2.95 | 80% | 58% | 59% | 46% | 65% | 56% | normal goals; AVOID 1X2 favourites; no steady team |
| Germany Bundesliga | 378 | 3.29 | 83% | 65% | 61% | 45% | 75% | 39% | GOALS league; favourites ok |
| Greece Super League | 298 | 2.61 | 76% | 50% | 49% | 43% | 73% | 29% | normal goals; favourites ok; no steady team |
| Ireland Premier Division | 360 | 2.62 | 74% | 49% | 57% | 42% | 63% | 36% | normal goals; AVOID 1X2 favourites; no steady team |
| Italy Serie A | 480 | 2.58 | 73% | 49% | 48% | 41% | 72% | 35% | normal goals; favourites ok; only Inter steady |
| Italy Serie B | 480 | 2.58 | 77% | 49% | 55% | 44% | 83% | 60% | normal goals; favourites reliable; only Frosinone steady |
| Japan J1 League | 510 | 2.55 | 69% | 48% | 49% | 45% | 81% | 40% | normal goals; favourites reliable; no steady team |
| Mexico Liga MX | 470 | 2.94 | 79% | 55% | 60% | 44% | 68% | 26% | normal goals; AVOID 1X2 favourites; no steady team |
| Netherlands Eredivisie | 405 | 3.33 | 87% | 64% | 64% | 42% | 69% | 39% | GOALS league; favourites ok |
| Norway Eliteserien | 440 | 3.22 | 84% | 63% | 58% | 49% | 78% | 42% | GOALS league; favourites reliable; strong home edge |
| Poland Ekstraklasa | 421 | 2.80 | 78% | 54% | 60% | 46% | 57% | 61% | normal goals; AVOID 1X2 favourites; no steady team |
| Portugal Primeira | 396 | 2.68 | 74% | 54% | 48% | 41% | 79% | 22% | normal goals; favourites reliable |
| Romania Superliga | 433 | 2.58 | 72% | 47% | 51% | 47% | 70% | 33% | normal goals; favourites ok; no steady team |
| Russia Premier League | 256 | 2.58 | 75% | 48% | 54% | 45% | 73% | 31% | normal goals; favourites ok |
| Scotland Champ | 244 | 2.37 | 71% | 42% | 45% | 40% | 62% | 40% | UNDERS league; AVOID 1X2 favourites; no steady team |
| Scotland Prem | 297 | 2.79 | 78% | 54% | 53% | 44% | 72% | 42% | normal goals; favourites ok; only Rangers steady |
| Spain La Liga | 489 | 2.76 | 78% | 52% | 57% | 48% | 80% | 70% | normal goals; favourites reliable; strong home edge; only Barcelona steady |
| Spain Segunda | 593 | 2.65 | 72% | 50% | 55% | 45% | 71% | 32% | normal goals; favourites ok; no steady team |
| Sweden Allsvenskan | 456 | 2.85 | 79% | 52% | 52% | 40% | 65% | 5% | normal goals; AVOID 1X2 favourites; no steady team |
| Switzerland Super League | 300 | 3.40 | 86% | 69% | 67% | 41% | 67% | 33% | GOALS league; AVOID 1X2 favourites; no steady team |
| Turkey Super Lig | 396 | 2.73 | 77% | 55% | 53% | 43% | 72% | 44% | normal goals; favourites ok; only Trabzonspor steady |
| USA MLS | 1035 | 3.13 | 81% | 61% | 62% | 45% | 65% | 33% | GOALS league; AVOID 1X2 favourites; no steady team |

## Team types per league

### Argentina Liga Profesional
- **Steady (any market):** none
- **Home-only (back at home, never away):** Argentinos Jrs, Estudiantes L.P., Instituto, Gimnasia Mendoza
- **Upside-down (better away):** none

### Austria Bundesliga
- **Steady (any market):** none
- **Home-only (back at home, never away):** Altach, Ried, BW Linz
- **Upside-down (better away):** none

### Belgium Pro League
- **Steady (any market):** Club Brugge
- **Home-only (back at home, never away):** St. Gilloise, Anderlecht
- **Upside-down (better away):** Cercle Brugge, Dender, Standard

### Brazil Serie A
- **Steady (any market):** none
- **Home-only (back at home, never away):** Fluminense, Bahia, Atletico-MG, Mirassol, Sao Paulo, Vitoria, Gremio
- **Upside-down (better away):** none

### China Super League
- **Steady (any market):** Shanghai Port
- **Home-only (back at home, never away):** Dalian Yingbo, Yunnan Yukun, Shenzhen Xinpengcheng, Qingdao Hainiu
- **Upside-down (better away):** none

### Denmark Superliga
- **Steady (any market):** none
- **Home-only (back at home, never away):** none
- **Upside-down (better away):** none

### England Championship
- **Steady (any market):** none
- **Home-only (back at home, never away):** Watford
- **Upside-down (better away):** none

### England L1
- **Steady (any market):** none
- **Home-only (back at home, never away):** Bolton, Stevenage, Blackpool, Wigan
- **Upside-down (better away):** none

### England L2
- **Steady (any market):** none
- **Home-only (back at home, never away):** Cambridge
- **Upside-down (better away):** Harrogate

### England National
- **Steady (any market):** Boreham Wood, Rochdale, York
- **Home-only (back at home, never away):** Hornchurch, Altrincham
- **Upside-down (better away):** Worthing

### England PL
- **Steady (any market):** Arsenal
- **Home-only (back at home, never away):** Leeds
- **Upside-down (better away):** Tottenham

### Finland Veikkausliiga
- **Steady (any market):** none
- **Home-only (back at home, never away):** Ilves, TPS
- **Upside-down (better away):** none

### France Ligue 1
- **Steady (any market):** Paris SG
- **Home-only (back at home, never away):** Lens, Lyon, Rennes
- **Upside-down (better away):** none

### France Ligue 2
- **Steady (any market):** none
- **Home-only (back at home, never away):** Troyes
- **Upside-down (better away):** Amiens, Boulogne, Red Star

### Germany 2. Bundesliga
- **Steady (any market):** none
- **Home-only (back at home, never away):** Schalke 04, Kaiserslautern, Darmstadt, Karlsruhe, Bielefeld
- **Upside-down (better away):** none

### Germany Bundesliga
- **Steady (any market):** Bayern Munich, Dortmund
- **Home-only (back at home, never away):** RB Leipzig, Freiburg
- **Upside-down (better away):** Mainz, Wolfsburg

### Greece Super League
- **Steady (any market):** none
- **Home-only (back at home, never away):** AEK, PAOK
- **Upside-down (better away):** none

### Ireland Premier Division
- **Steady (any market):** none
- **Home-only (back at home, never away):** Shamrock Rovers, Cork City
- **Upside-down (better away):** Shelbourne

### Italy Serie A
- **Steady (any market):** Inter
- **Home-only (back at home, never away):** none
- **Upside-down (better away):** Bologna, Udinese

### Italy Serie B
- **Steady (any market):** Frosinone
- **Home-only (back at home, never away):** Venezia, Palermo, Monza, Sampdoria, Virtus Entella
- **Upside-down (better away):** none

### Japan J1 League
- **Steady (any market):** none
- **Home-only (back at home, never away):** Urawa Reds
- **Upside-down (better away):** none

### Mexico Liga MX
- **Steady (any market):** none
- **Home-only (back at home, never away):** Tigres UANL, Club Tijuana, Santos Laguna, Mazatlan FC
- **Upside-down (better away):** Atl. San Luis

### Netherlands Eredivisie
- **Steady (any market):** Feyenoord, PSV Eindhoven
- **Home-only (back at home, never away):** Go Ahead Eagles, Zwolle, Volendam
- **Upside-down (better away):** none

### Norway Eliteserien
- **Steady (any market):** Bodo/Glimt, Viking
- **Home-only (back at home, never away):** Molde, Sandefjord, Bryne, Start
- **Upside-down (better away):** none

### Poland Ekstraklasa
- **Steady (any market):** none
- **Home-only (back at home, never away):** GKS Katowice, Arka Gdynia, Radomiak Radom
- **Upside-down (better away):** none

### Portugal Primeira
- **Steady (any market):** Benfica, Porto, Sp Lisbon
- **Home-only (back at home, never away):** Guimaraes
- **Upside-down (better away):** Casa Pia

### Romania Superliga
- **Steady (any market):** none
- **Home-only (back at home, never away):** Univ. Craiova, Dinamo Bucuresti, FC Botosani, Farul Constanta, Csikszereda M. Ciuc, FC Voluntari
- **Upside-down (better away):** none

### Russia Premier League
- **Steady (any market):** Krasnodar, Zenit
- **Home-only (back at home, never away):** Spartak Moscow, CSKA Moscow, Krylya Sovetov, Akhmat Grozny, Dynamo Makhachkala
- **Upside-down (better away):** Akron Togliatti, FK Rostov

### Scotland Champ
- **Steady (any market):** none
- **Home-only (back at home, never away):** none
- **Upside-down (better away):** none

### Scotland Prem
- **Steady (any market):** Rangers
- **Home-only (back at home, never away):** Hearts, Dundee
- **Upside-down (better away):** none

### Spain La Liga
- **Steady (any market):** Barcelona
- **Home-only (back at home, never away):** Ath Madrid, Mallorca, Vallecano, Osasuna, Ath Bilbao, Elche
- **Upside-down (better away):** none

### Spain Segunda
- **Steady (any market):** none
- **Home-only (back at home, never away):** Almeria, Eibar, Huesca
- **Upside-down (better away):** none

### Sweden Allsvenskan
- **Steady (any market):** none
- **Home-only (back at home, never away):** Kalmar
- **Upside-down (better away):** Degerfors, Malmo FF

### Switzerland Super League
- **Steady (any market):** none
- **Home-only (back at home, never away):** none
- **Upside-down (better away):** none

### Turkey Super Lig
- **Steady (any market):** Trabzonspor
- **Home-only (back at home, never away):** Genclerbirligi
- **Upside-down (better away):** none

### USA MLS
- **Steady (any market):** none
- **Home-only (back at home, never away):** Nashville SC, Charlotte, Colorado Rapids, Real Salt Lake, Portland Timbers, New York Red Bulls
- **Upside-down (better away):** none


## Clubs Bayo asked about (7 Nov)
- **Galatasaray:** near-steady. Over 2 seasons they scored in 89% of games, just under the 90% bar, but have the best points in Turkey: 2.32 per game (2.55 home, 2.09 away). This season: 8-1-1, 2.3 goals per game. Treat as steady.
- **Trabzonspor:** steady on the numbers. 91% scored, 2.18 ppg at home and 1.95 away; this season 7-1-2 with 2.4 goals per game. It **is** the ex-Liverpool Mohamed Salah: he signed a 2-year deal in Aug 2026 (ahram.org.eg, beinsports.com) and scored a brace v Başakşehir. They qualify on results either way.
- **Al Hilal (Saudi Arabia):** not in our 2-season data files. In the FotMob scan this season: 10-0-1, scored in 91%, 2.91 goals per game. On DOMINANT_TEAMS.
- **Al Nassr (Saudi Arabia):** this season 9-1-1, scored in 100%, 2.55 goals per game. On DOMINANT_TEAMS.
- **Al Hilal Omdurman (Sudan):** war-time setup. The first team plays in **Rwanda's National Soccer League** in 2026-27 (5th after 1 game, per vavel.com) and in the CAF Champions League, where they beat Aigle Noir in Sep 2026. Their reserve side plays in Sudan, and Al Merrikh were named 2025-26 Sudan champions after an appeal (rsssf.org, 4score.ru). Too few games this season to rate them; re-check once Rwanda has 8+ games.
