"""Grade a player-prop leg A, B or C from the player's games before the slate date.

Backtest (src/backtest_legs.py, 1,910 lines that hit in all of the last 10, 7 Nov - 2 Dec 2026):
  A  hit the line in EVERY game this season, AND the last-10 and last-5 averages are both at least
     2x the line                                                  -> 96.6% early season, 98.1% later
  B  hit in all of the last 10 and the last-10 average is at least 1.75x the line -> about 94%
  C  anything else (including 10/10 lines with a thin cushion)                     -> about 89%
In our own slips (13 Nov - 29 Nov): A legs 40/40, B 61/64, C 79/86. All 10 misses were B or C.

Use: build slips from A legs; a slip's chance is roughly the product of its legs' grade rates.
Usage: python -m src.leg_grade --date 2026-12-03 [--min-grade A]   (lists A/B legs for the slate)
"""

import argparse
import json
import os
import statistics

from src.bref_parser import norm_team

GRADE_RATE = {"A": 0.965, "B": 0.92, "C": 0.88}  # updated with 3-12 Dec results
LINES = {"pts": [10, 15, 18, 20, 25, 30, 35], "reb": [4, 5, 6, 8, 10, 12], "ast": [2, 4, 5, 6, 8, 10],
         "pra": [20, 25, 30, 35, 40, 45, 50]}
NAMES = {"pts": "Points", "reb": "Rebounds", "ast": "Assists", "pra": "PRA"}


def stat_value(g: dict, stat: str) -> int:
    return g["pts"] + g["reb"] + g["ast"] if stat == "pra" else g.get(stat, 0)


def grade_leg(games: list[dict], stat: str, line: int, before: str | None = None) -> tuple[str, dict]:
    played = sorted((g for g in games if g.get("season") == "2026-27" and g["min"] > 0
                     and (before is None or g["date"] < before)), key=lambda g: g["date"])
    if len(played) < 5:
        return "C", {"reason": "fewer than 5 games"}
    v = [stat_value(g, stat) for g in played]
    v10 = v[-10:]
    info = {"season_low": min(v), "l10_low": min(v10), "l10_avg": round(statistics.mean(v10), 1),
            "l5_avg": round(statistics.mean(v10[-5:]), 1), "games": len(v),
            "ratio": round(statistics.mean(v10) / line, 2)}
    if min(v) >= line and statistics.mean(v10) >= 2 * line and statistics.mean(v10[-5:]) >= 2 * line:
        return "A", info
    if min(v10) >= line and statistics.mean(v10) >= 1.75 * line:
        return "B", info
    return "C", info


def slip_chance(grades: list[str]) -> float:
    p = 1.0
    for g in grades:
        p *= GRADE_RATE[g]
    return p


def slate_legs(target_date: str, data_dir: str, min_grade: str = "B") -> list[dict]:
    with open(os.path.join(data_dir, f"nba_data_cache_{target_date}.json")) as f:
        C = json.load(f)
    with open(os.path.join(data_dir, f"predictions_{target_date}.json")) as f:
        P = json.load(f)
    with open(os.path.join(data_dir, f"master_analytics_{target_date}.json")) as f:
        M = json.load(f)
    status = {n: v[0] for t in M["merged_injuries"].values() for n, v in t.items()}
    game_of = {t: g for g in P["games"] for t in (g["home"], g["away"])}
    keep = "A" if min_grade == "A" else "AB"
    out = []
    for p in C["player_appearances"].values():
        played = [g for g in p["games"] if g.get("season") == "2026-27" and g["min"] > 0][-10:]
        if len(played) < 8:
            continue
        team = norm_team(played[-1]["team"])
        if team not in game_of or status.get(p["name"], "Available").lower() not in ("available",):
            continue
        mins = [g["min"] for g in played]
        if statistics.mean(mins) < 26 or min(mins) < 20:
            continue
        for stat, lines in LINES.items():
            best = None
            for line in lines:
                gr, info = grade_leg(p["games"], stat, line)
                if gr in keep:
                    best = (line, gr, info)
            if best:
                g = game_of[team]
                out.append({"game": f"{g['away']} @ {g['home']}", "syd_time": g["syd_time"], "team": team,
                            "player": p["name"], "stat": stat, "line": best[0], "label": f"{best[0]}+ {NAMES[stat]}",
                            "grade": best[1], "blowout": g["blowout"], **best[2]})
    return sorted(out, key=lambda r: (r["syd_time"], r["game"], r["grade"], r["player"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", required=True)
    ap.add_argument("--min-grade", default="B", choices=["A", "B"])
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    a = ap.parse_args()
    for r in slate_legs(a.date, os.path.join(root, "data"), a.min_grade):
        print(f"{r['syd_time'][:8]} {r['game']:10s} {r['grade']} {r['player']:26s} {r['label']:14s} "
              f"season low {r['season_low']}, L10 avg {r['l10_avg']}, L5 avg {r['l5_avg']} ({r['ratio']}x) blowout {r['blowout']}")
