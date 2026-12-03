# Low-risk (last week's recipe)'s picks — 2026-11-29 (US ET) slate

Estimated chance the whole slip lands: 53% (A legs 97%, B 94%, C 89%, from the backtest).

| Verdict | Grade | Player | Pick | L10 hits | L10 low | Min range | Status | Reason |
|---|---|---|---|---|---|---|---|---|
| Keep | C | Jalen Brunson | 15+ Points | 10/10 | 19 | 28-41 | Available | Steady minutes and a strong recent hit rate. Grade C: only A legs (every game this season, average 2x the line) hit 97%+ in the backtest. |
| Keep | C | Karl-Anthony Towns | 8+ Rebounds | 10/10 | 10 | 27-43 | Available | Steady minutes and a strong recent hit rate. Grade C: only A legs (every game this season, average 2x the line) hit 97%+ in the backtest. |
| Keep | A | Nickeil Alexander-Walker | 10+ Points | 10/10 | 16 | 28-41 | Available | Steady minutes and a strong recent hit rate. |
| Keep | C | Nikola Jokic | 15+ Points | 10/10 | 17 | 33-42 | Available | Steady minutes and a strong recent hit rate. Grade C: only A legs (every game this season, average 2x the line) hit 97%+ in the backtest. |
| Keep | B | Jamal Murray | 10+ Points | 10/10 | 14 | 32-45 | Available | Steady minutes and a strong recent hit rate. Grade B: only A legs (every game this season, average 2x the line) hit 97%+ in the backtest. |
| Keep | B | Scottie Barnes | 15+ Points | 10/10 | 17 | 31-39 | Available | Steady minutes and a strong recent hit rate. Grade B: only A legs (every game this season, average 2x the line) hit 97%+ in the backtest. |
| Keep | B | Darius Garland | 10+ Points | 10/10 | 12 | 25-37 | Available | Steady minutes and a strong recent hit rate. Grade B: only A legs (every game this season, average 2x the line) hit 97%+ in the backtest. |
| Keep | B | Yaxel Lendeborg | 4+ Rebounds | 10/10 | 5 | 24-37 | Available | Steady minutes and a strong recent hit rate. Grade B: only A legs (every game this season, average 2x the line) hit 97%+ in the backtest. |

(applied in order)
  Remove      player is Out/Doubtful/Questionable/Day-To-Day on the latest official report,
              or averages under 18 minutes over the last 10 games,
              or hit the line in under 80% of the last 10 games.
  Borderline  the player is listed Probable with an injury (22 Nov ET: Cade Cunningham, Probable
              with knee soreness, scored 5 against a 12+ line),
              or the stat is blocks or steals (high game-to-game swing),
              or the player had a game under 16 minutes in the last 10 (unstable role),
              or the shot volume behind the stat is falling: for threes, three-point attempts;
              for points, field-goal attempts. Falling means the last-5 average is under 85% of
              the last-10 average, or the last game is under 75% of it. (Jamal Murray, 14 Nov ET:
              3PA fell 16 -> 3 over ten games before he went 0-for on a 2+ threes leg.)
              Threes also get a shooting-maths check: with n = average three-point attempts and
              p = three-point percentage over the last 10, the binomial chance of making the line
              must be at least 85%, or the pick is Borderline. A 9/10 hit rate on 2+ threes can
              hide a real chance near 80% (Murray: ~8 attempts at 38%).
              or, for assists and rebounds, the count maths is weak: treating the stat as a
              Poisson count with the last-10 average as its mean, the chance of reaching the
              line is under 88% (16 Nov ET: LaMelo Ball 4+ assists ~85%, got 0; Jokic 8+
              assists ~73%, got 7),
              or the cushion is thin: the last-10 average is less than 25% above the line
              (Jokic 8+ assists, 16 Nov ET: averaged 9.5, got 7).
  Keep        everything else.
  Grade       A/B/C from src/leg_grade.py; every pick shows it, and the slip's estimated chance is
              the product of its legs' grade hit rates.
A hit rate is what happened in past games, not a probability for the next one.
