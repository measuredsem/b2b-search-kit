#!/usr/bin/env python3
"""Validate AI visibility data files and build the HTML report.

Usage:
    python3 build_report.py --data <folder> --check
    python3 build_report.py --data <folder> --out ai-visibility-report.html

The folder holds client.json, groups.json, answers.json, statements.json and
(optionally) notes.json, as described in references/data-model.md. The report
is one self-contained HTML file built from assets/report-template.html.
"""
import argparse
import json
import os
import sys
from collections import Counter, defaultdict

TIERS = ["Not named", "Mentioned", "Listed", "Recommended", "Top pick"]
STATUSES = {"Answered", "Failed", "No answer"}
SENTIMENTS = {"Positive", "Neutral", "Mixed", "Negative", ""}
FRAMINGS = {"Critical", "Inaccurate", "Qualifying", "Narrow positioning", "Positive", "Neutral"}
FLAGGED = ["Critical", "Inaccurate", "Qualifying", "Narrow positioning"]
HERE = os.path.dirname(os.path.abspath(__file__))


def load(folder, name, default=None):
    p = os.path.join(folder, name)
    if not os.path.exists(p):
        if default is not None:
            return default
        sys.exit(f"Missing {p}")
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def validate(client, groups, answers, statements):
    errs = []
    for k in ("client", "brands"):
        if not client.get(k):
            errs.append(f"client.json: missing {k}")
    gnames = {g["group"] for g in groups}
    if "All prompts" not in gnames:
        errs.append('groups.json: add {"group": "All prompts", "kind": "All", "order": 0}')
    for i, a in enumerate(answers):
        where = f"answers[{i}]"
        for k in ("check_no", "check_date", "prompt_id", "prompt", "engine", "status"):
            if a.get(k) in (None, ""):
                errs.append(f"{where}: missing {k}")
        if a.get("status") not in STATUSES:
            errs.append(f"{where}: status must be one of {sorted(STATUSES)}")
        if a.get("status") == "Answered":
            if a.get("tier") not in TIERS:
                errs.append(f"{where}: tier must be one of {TIERS}")
            elif int(a.get("tier_rank", -1)) != TIERS.index(a["tier"]):
                errs.append(f"{where}: tier_rank {a.get('tier_rank')} does not match tier {a['tier']}")
            if a.get("sentiment", "") not in SENTIMENTS:
                errs.append(f"{where}: bad sentiment {a.get('sentiment')}")
            if a.get("tier") == "Not named" and a.get("sentiment"):
                errs.append(f"{where}: sentiment set but brand not named")
        g = a.get("group")
        if g and g not in gnames:
            errs.append(f"{where}: group '{g}' not in groups.json")
    for i, s in enumerate(statements):
        if s.get("framing") not in FRAMINGS:
            errs.append(f"statements[{i}]: framing must be one of {sorted(FRAMINGS)}")
        if not s.get("text"):
            errs.append(f"statements[{i}]: empty text")
    return errs


def in_group(a, g):
    if g["group"] == "All prompts":
        return True
    return a.get("group") == g["group"] or a.get("branded") == g["group"]


def pct(n, d):
    return round(1000.0 * n / d) / 10 if d else None


def compute(client, groups, answers, statements):
    checks = sorted({int(a["check_no"]) for a in answers})
    latest = checks[-1]
    prev = checks[-2] if len(checks) > 1 else None
    engines = []
    for a in answers:
        if a["engine"] not in engines:
            engines.append(a["engine"])
    scopes = ["All engines"] + engines
    groups = sorted(groups, key=lambda g: g.get("order", 99))
    dates = {}
    for a in answers:
        dates.setdefault(int(a["check_no"]), a["check_date"])

    metrics = {}
    for c in checks:
        for sc in scopes:
            for g in groups:
                rows = [a for a in answers if int(a["check_no"]) == c and (sc == "All engines" or a["engine"] == sc) and in_group(a, g)]
                ans = [a for a in rows if a["status"] == "Answered"]
                t = Counter(int(a["tier_rank"]) for a in ans)
                sent = Counter(a.get("sentiment") for a in ans if a.get("sentiment"))
                sent_n = sum(sent.values())
                prompts = {a["prompt_id"] for a in rows}
                named_p = {a["prompt_id"] for a in ans if int(a["tier_rank"]) > 0}
                metrics[(c, sc, g["group"])] = {
                    "answers": len(ans),
                    "failed": sum(1 for a in rows if a["status"] == "Failed"),
                    "no_answer": sum(1 for a in rows if a["status"] == "No answer"),
                    "top": t[4], "rec": t[3], "listed": t[2], "mentioned": t[1], "not_named": t[0],
                    "named": len(ans) - t[0],
                    "rec_rate": pct(t[4] + t[3], len(ans)), "top_rate": pct(t[4], len(ans)),
                    "mention_rate": pct(len(ans) - t[0], len(ans)),
                    "prompts": len(prompts), "prompts_named": len(named_p),
                    "sent_n": sent_n, "pos": sent["Positive"], "neu": sent["Neutral"],
                    "mix": sent["Mixed"], "neg": sent["Negative"],
                    "pos_share": pct(sent["Positive"], sent_n),
                    "engines_answered": len({a["engine"] for a in ans}),
                    "engines_total": len({a["engine"] for a in rows}),
                }

    def delta(sc, g, f):
        if prev is None:
            return None
        a, b = metrics[(latest, sc, g)].get(f), metrics[(prev, sc, g)].get(f)
        return None if a is None or b is None else round(10 * (a - b)) / 10

    flagged = defaultdict(int)
    for s in statements:
        if s["framing"] in FLAGGED:
            for sc in ("All engines", s.get("engine")):
                flagged[(int(s["check_no"]), sc, s["framing"])] += 1
                flagged[(int(s["check_no"]), sc, "Flagged")] += 1

    picks = defaultdict(Counter)
    brands = set(client["brands"])
    for a in answers:
        if int(a["check_no"]) == latest and a["status"] == "Answered" and a.get("favored"):
            for sc in ("All engines", a["engine"]):
                picks[sc][a["favored"]] += 1

    matrix = {}
    for a in answers:
        if int(a["check_no"]) != latest:
            continue
        r = matrix.setdefault(a["prompt_id"], {"prompt": a["prompt"], "group": a.get("group", ""), "cells": {}, "best": -1, "fav": Counter()})
        r["cells"][a["engine"]] = a["tier"] if a["status"] == "Answered" else a["status"]
        if a["status"] == "Answered":
            r["best"] = max(r["best"], int(a["tier_rank"]))
            if a.get("favored"):
                r["fav"][a["favored"]] += 1
    prompt_rows = [{"prompt": r["prompt"], "group": r["group"], "cells": r["cells"],
                    "best": TIERS[r["best"]] if r["best"] >= 0 else "No answers",
                    "fav": r["fav"].most_common(1)[0][0] if r["fav"] else ""} for r in matrix.values()]

    def scope_block(sc):
        def m(g):
            return metrics[(latest, sc, g)]
        topic = [g["group"] for g in groups if g.get("kind") == "Topic"]
        tm = [(g, m(g)) for g in topic if m(g)["answers"]]
        best = max(tm, key=lambda x: (x[1]["rec_rate"] or 0, x[1]["mention_rate"] or 0))[0] if tm else ""
        worst = min(tm, key=lambda x: x[1]["mention_rate"] or 0) if tm else None
        st = [s for s in statements if int(s["check_no"]) == latest and (sc == "All engines" or s.get("engine") == sc)]
        order = {f: i for i, f in enumerate(FLAGGED)}
        flagged_list = sorted([s for s in st if s["framing"] in FLAGGED], key=lambda s: order[s["framing"]])
        seen, pos_list = set(), []
        for s in st:
            if s["framing"] == "Positive" and s["text"].lower()[:60] not in seen and len(pos_list) < 8:
                seen.add(s["text"].lower()[:60])
                pos_list.append(s)
        return {
            "all": m("All prompts"),
            "branded": m("Branded") if ("Branded" in {g["group"] for g in groups}) else None,
            "d_rec": delta(sc, "All prompts", "rec_rate"),
            "d_mention": delta(sc, "All prompts", "mention_rate"),
            "d_pos": delta(sc, "Branded", "pos_share") if any(g["group"] == "Branded" for g in groups) else None,
            "groups": [{"group": g["group"], **m(g["group"])} for g in groups if g["group"] != "All prompts"],
            "engines": [{"engine": e, **metrics[(latest, e, "All prompts")]} for e in engines] if sc == "All engines" else [],
            "best_topic": best,
            "worst_topic": worst[0] if worst else "",
            "worst_zero": bool(worst and worst[1]["named"] == 0),
            "flag_counts": {f: flagged[(latest, sc, f)] for f in FLAGGED + ["Flagged"]},
            "flagged": flagged_list, "positive": pos_list,
            "picks": [{"brand": b, "n": n, "client": b in brands} for b, n in picks[sc].most_common(10)],
            "trend": [{"date": dates[c],
                       "rec": metrics[(c, sc, "All prompts")]["rec_rate"],
                       "mention": metrics[(c, sc, "All prompts")]["mention_rate"],
                       "pos": metrics[(c, sc, "Branded")]["pos_share"] if any(g["group"] == "Branded" for g in groups) else None,
                       "flag": flagged[(c, sc, "Flagged")]} for c in checks],
        }

    return {
        "client": client, "latest": latest, "latest_date": dates[latest],
        "prev_date": dates.get(prev) if prev else None, "checks": len(checks),
        "engines": engines, "scopes": {sc: scope_block(sc) for sc in scopes},
        "prompts": prompt_rows,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", default="ai-visibility-report.html")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--template", default=os.path.join(HERE, "..", "assets", "report-template.html"))
    a = ap.parse_args()
    client = load(a.data, "client.json")
    groups = load(a.data, "groups.json")
    answers = load(a.data, "answers.json")
    statements = load(a.data, "statements.json", [])
    notes = load(a.data, "notes.json", {})
    errs = validate(client, groups, answers, statements)
    if errs:
        print("Data problems:")
        for e in errs[:60]:
            print("  " + e)
        if len(errs) > 60:
            print(f"  ... and {len(errs) - 60} more")
        sys.exit(1)
    data = compute(client, groups, answers, statements)
    data["notes"] = notes
    s = data["scopes"]["All engines"]["all"]
    print(f"OK: {len(answers)} rows, {data['checks']} check(s), latest {data['latest_date']}; "
          f"{s['answers']} answers, recommended {s['rec_rate']}%, named {s['mention_rate']}%")
    if a.check:
        return
    tpl = open(a.template, encoding="utf-8").read()
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = tpl.replace("/*__DATA__*/null", payload).replace("__TITLE__", f"AI visibility report: {client['client']}")
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
