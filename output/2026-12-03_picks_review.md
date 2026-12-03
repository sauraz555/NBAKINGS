# Low risk's picks — 2026-12-03 (US ET) slate

Estimated chance the whole slip lands: 76% (A legs 97%, B 94%, C 89%, from the backtest).

| Verdict | Grade | Player | Pick | L10 hits | L10 low | Min range | Status | Reason |
|---|---|---|---|---|---|---|---|---|
| Keep | A | Giannis Antetokounmpo | 10+ Points | 10/10 | 20 | 29-36 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Giannis Antetokounmpo | 6+ Rebounds | 10/10 | 9 | 29-36 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Giannis Antetokounmpo | 20+ PRA | 10/10 | 39 | 29-36 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Anthony Davis | 4+ Rebounds | 10/10 | 4 | 31-44 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Davion Mitchell | 2+ Assists | 10/10 | 3 | 32-40 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Trae Young | 2+ Assists | 10/10 | 4 | 26-45 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Donovan Mitchell | 10+ Points | 10/10 | 11 | 23-37 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Donovan Mitchell | 2+ Assists | 10/10 | 3 | 23-37 | Available | Steady minutes and a strong recent hit rate. |
| Keep | A | Josh Giddey | 4+ Assists | 10/10 | 5 | 22-41 | Available | Steady minutes and a strong recent hit rate. |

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
