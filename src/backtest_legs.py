"""Backtest the leg-picking rules on every player-game this season.

For each game a player played, it looks only at his games BEFORE that date, picks the line our
rules would have picked (highest standard line he hit in all of his last 10, with a cushion), then
checks whether that line hit. Results are grouped by stat, cushion, back-to-back, home/away,
final margin and minutes stability, so each rule can be judged on hundreds of legs instead of the
few dozen we actually bet.

Writes output/backtest_legs.md and bets/backtest_legs.csv.
Usage: python -m src.backtest_legs --cache data/nba_data_cache_<date>.json
"""

import argparse
import collections
import csv
import datetime as dt
import json
import os
import statistics

LINES = {"pts": [10, 15, 18, 20, 25, 30], "reb": [4, 5, 6, 8, 10], "ast": [2, 4, 5, 6, 8],
         "pra": [20, 25, 30, 35, 40, 45]}
CUSHION = {"pts": 2, "pra": 2, "reb": 1, "ast": 1}


def _val(g, s):
    return g["pts"] + g["reb"] + g["ast"] if s == "pra" else g[s]


def build_legs(cache: dict) -> list[dict]:
    team_dates = collections.defaultdict(set)
    for p in cache["player_appearances"].values():
        for g in p["games"]:
            team_dates[g["team"]].add(g["date"])
    legs = []
    for p in cache["player_appearances"].values():
        games = sorted((g for g in p["games"] if g.get("season") == "2026-27" and g["min"] > 0), key=lambda g: g["date"])
        for i in range(10, len(games)):
            prior, g = games[i - 10:i], games[i]
            mins = [x["min"] for x in prior]
            if statistics.mean(mins) < 28 or min(mins) < 22:
                continue
            day_before = (dt.date.fromisoformat(g["date"]) - dt.timedelta(days=1)).isoformat()
            b2b = day_before in team_dates[g["team"]]
            for s, lines in LINES.items():
                vals = [_val(x, s) for x in prior]
                pick = None
                for line in lines:
                    if min(vals) >= line + CUSHION[s]:
                        pick = line
                if pick is None:
                    continue
                avg = statistics.mean(vals)
                legs.append({
                    "date": g["date"], "player": p["name"], "team": g["team"], "stat": s, "line": pick,
                    "actual": _val(g, s), "hit": int(_val(g, s) >= pick),
                    "avg_over_line": round(avg / pick, 2), "low_minus_line": min(vals) - pick,
                    "b2b": int(b2b), "home": int(g["home_away"] == "H"),
                    "margin": abs(g["margin"]), "won": int(g["margin"] > 0),
                    "min_cv": round(statistics.pstdev(mins) / statistics.mean(mins), 2),
                    "last_min_drop": int(mins[-1] < 0.8 * statistics.mean(mins)),
                    "minutes": g["min"],
                })
    return legs


def _rate(rows):
    return (sum(r["hit"] for r in rows) / len(rows), len(rows)) if rows else (0, 0)


def report(legs: list[dict]) -> str:
    out = ["# Backtest of the leg-picking rules", "",
           f"{len(legs)} legs from {min(l['date'] for l in legs)} to {max(l['date'] for l in legs)}. "
           "Each leg is the highest standard line the player hit in all of his previous 10 games, "
           "with a cushion (points and PRA: low at least 2 above the line; rebounds and assists: 1).", ""]

    def table(title, key_fn, order=None):
        groups = collections.defaultdict(list)
        for l in legs:
            groups[key_fn(l)].append(l)
        out.extend([f"## {title}", "", "| Group | Legs | Hit rate |", "|---|---|---|"])
        for k in (order or sorted(groups)):
            if k in groups:
                r, n = _rate(groups[k])
                out.append(f"| {k} | {n} | {r:.1%} |")
        out.append("")

    table("By stat", lambda l: l["stat"])
    table("By cushion (10-game average ÷ line)", lambda l: "under 1.5x" if l["avg_over_line"] < 1.5 else
          "1.5-2x" if l["avg_over_line"] < 2 else "2x or more", ["under 1.5x", "1.5-2x", "2x or more"])
    table("By lowest-in-10 minus line", lambda l: f"{min(l['low_minus_line'], 6)}{'+' if l['low_minus_line'] >= 6 else ''}")
    table("Back-to-back (second night)", lambda l: "back-to-back" if l["b2b"] else "rested")
    table("Home or away", lambda l: "home" if l["home"] else "away")
    table("Final margin (known only after the game)", lambda l: "0-9" if l["margin"] < 10 else "10-19" if l["margin"] < 20 else "20+",
          ["0-9", "10-19", "20+"])
    table("Team won or lost", lambda l: "won" if l["won"] else "lost")
    table("Minutes stability (spread of last-10 minutes)", lambda l: "steady (<10%)" if l["min_cv"] < 0.10 else
          "medium (10-15%)" if l["min_cv"] < 0.15 else "unsteady (15%+)", ["steady (<10%)", "medium (10-15%)", "unsteady (15%+)"])
    table("Minutes dropped in the last game", lambda l: "dropped 20%+" if l["last_min_drop"] else "normal")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", required=True)
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    a = ap.parse_args()
    legs = build_legs(json.load(open(a.cache)))
    os.makedirs(os.path.join(root, "bets"), exist_ok=True)
    with open(os.path.join(root, "bets", "backtest_legs.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(legs[0]))
        w.writeheader()
        w.writerows(legs)
    md = report(legs)
    with open(os.path.join(root, "output", "backtest_legs.md"), "w") as f:
        f.write(md)
    print(md)
