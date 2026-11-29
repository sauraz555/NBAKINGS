"""Grade every saved slip (data/picks_<date>*.json) against ESPN final box scores.

Writes bets/bets_log.csv (one row per leg) and prints a per-slip summary.
Usage: python -m src.grade_slips
"""
import csv, glob, json, os, re, unicodedata, urllib.request

ESPN = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _plain(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().replace(".", "")


def _int(x):
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def _json(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def box_for(date, cache_dir):
    path = os.path.join(cache_dir, f"box_{date}.json")
    if os.path.exists(path):
        return json.load(open(path))
    sb = _json(f"{ESPN}/scoreboard?dates={date.replace('-', '')}")
    out, final = {}, True
    for e in sb["events"]:
        if e["status"]["type"]["state"] != "post":
            final = False
            continue
        margin = abs(int(e["competitions"][0]["competitors"][0]["score"]) - int(e["competitions"][0]["competitors"][1]["score"]))
        s = _json(f"{ESPN}/summary?event={e['id']}")
        for tm in s["boxscore"].get("players", []):
            for grp in tm["statistics"]:
                for a in grp["athletes"]:
                    d = dict(zip(grp["keys"], a.get("stats") or []))
                    if not d:
                        out[_plain(a["athlete"]["displayName"])] = {"dnp": True, "game": e["shortName"], "margin": margin}
                        continue
                    tpm = (d.get("threePointFieldGoalsMade-threePointFieldGoalsAttempted") or "0-0").split("-")[0]
                    v = {k: _int(d.get(k2)) for k, k2 in (("pts", "points"), ("reb", "rebounds"), ("ast", "assists"),
                                                                 ("stl", "steals"), ("blk", "blocks"))}
                    v.update(tpm=_int(tpm), min=_int(d.get("minutes")), game=e["shortName"], margin=margin)
                    v["pra"] = v["pts"] + v["reb"] + v["ast"]
                    out[_plain(a["athlete"]["displayName"])] = v
    if final:
        os.makedirs(cache_dir, exist_ok=True)
        json.dump(out, open(path, "w"))
    return out


def main():
    rows, summary = [], []
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "picks_*.json"))):
        spec = json.load(open(f))
        m = re.search(r"picks_(\d{4}-\d{2}-\d{2})(.*)\.json", f)
        date, tag = m.group(1), m.group(2).strip("_") or "main"
        box = box_for(date, os.path.join(ROOT, "bets", "cache"))
        if not box:
            continue
        hits = misses = void = 0
        miss_txt = []
        for p in spec["picks"]:
            b = box.get(_plain(p["player"]))
            stat, line = p["stat"], int(p["line"])
            if not b or b.get("dnp"):
                res, val, mins, margin = "void", "", "", (b or {}).get("margin", "")
                void += 1
            else:
                val, mins, margin = b.get(stat, 0), b["min"], b["margin"]
                res = "hit" if val >= line else "miss"
                if res == "hit":
                    hits += 1
                else:
                    misses += 1
                    miss_txt.append(f"{p['player']} {p['label']} -> {val} in {mins} min (margin {margin})")
            rows.append({"slate_et": date, "slip": tag, "owner": spec.get("owner", ""), "player": p["player"], "game": p.get("game", ""),
                         "stat": stat, "line": line, "result": res, "actual": val, "minutes": mins, "game_margin": margin})
        summary.append((date, tag, spec.get("owner", ""), hits, misses, void, miss_txt))
    os.makedirs(os.path.join(ROOT, "bets"), exist_ok=True)
    with open(os.path.join(ROOT, "bets", "bets_log.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for d, t, o, h, m_, v, mt in summary:
        print(f"{d} {t:5s} {o[:22]:22s} {'WIN ' if m_ == 0 else 'LOSS'} {h}/{h + m_} hit, {v} void" + ("".join("\n      x " + x for x in mt)))


if __name__ == "__main__":
    main()
