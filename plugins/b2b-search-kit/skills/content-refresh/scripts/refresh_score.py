#!/usr/bin/env python3
"""
refresh_score.py: score every page in an Ahrefs top-pages or Search Console
pages export for refresh potential, print the striking-distance shortlist and
build a 12-month refresh calendar.

The script does the mechanical work (encoding, delimiter, column mapping,
position bands, intent tags, rebound flags, calendar math). It cannot judge
whether a page is on-topic for the site; that judgment stays with the model,
using the site's focus statement.

Usage:
    python3 refresh_score.py <export.csv> [--out scored.csv] [--top 25]
        [--calendar refresh_calendar.csv] [--per-month 5] [--period 1|3|6|12]
        [--decline 20] [--start 1]
        [--url-col URL] [--traffic-col "Current traffic"]
        [--position-col "Current top keyword: Position"]
        [--volume-col "Current top keyword: Volume"]
        [--value-col "Current traffic value"] [--prev-col "Previous traffic"]
        [--keyword-col "Current top keyword"] [--include-langs]
        [--exclude off_topic.txt]   # URLs or URL regexes to drop (one per line)

Run it once with no column flags: it prints the headers it found and the
mapping it chose, so a wrong mapping can be fixed with the flags above.
"""

import argparse
import csv
import datetime as dt
import io
import re
import sys

ENCODINGS = ["utf-16", "utf-8-sig", "utf-8", "latin-1"]


def read_text(path):
    last_err = None
    for enc in ENCODINGS:
        try:
            with open(path, "r", encoding=enc) as f:
                data = f.read()
            if "\t" in data or "," in data:
                return data, enc
        except (UnicodeError, UnicodeDecodeError) as e:
            last_err = e
    if last_err:
        raise last_err
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read(), "utf-8(replace)"


def load_rows(path):
    data, enc = read_text(path)
    first = data.splitlines()[0] if data else ""
    delim = "\t" if first.count("\t") >= first.count(",") else ","
    rows = [r for r in csv.reader(io.StringIO(data), delimiter=delim) if any(c.strip() for c in r)]
    header = [h.strip().strip('"') for h in rows[0]]
    return header, rows[1:], enc, delim


COLMAP = {
    "url": ["url", "page", "top pages", "address", "original url", "landing page"],
    "traffic": ["current traffic", "sum_traffic", "traffic", "clicks", "organic traffic", "url clicks", "sessions"],
    "position": ["current top keyword: position", "top_keyword_best_position", "position", "avg. position",
                 "average position", "current position", "rank"],
    "volume": ["current top keyword: volume", "top_keyword_volume", "volume", "search volume", "vol"],
    "value": ["current traffic value", "traffic value", "value"],
    "prev": ["previous traffic", "sum_traffic_prev", "prev traffic", "previous clicks"],
    "keyword": ["current top keyword", "top_keyword", "top keyword", "keyword", "query"],
}


def auto_map(header):
    lower = [h.lower() for h in header]
    out = {}
    for field, cands in COLMAP.items():
        for c in cands:
            if c in lower:
                out[field] = header[lower.index(c)]
                break
    return out


def num(x):
    if x is None:
        return 0.0
    x = str(x).strip().replace(",", "").replace("$", "").replace("%", "")
    if x.lower() in ("", "-", "n/a", "na"):
        return 0.0
    try:
        return float(x)
    except ValueError:
        return 0.0


# Ahrefs API and connector exports report traffic value in USD cents
VALUE_DIV = 1.0

LANG_PREFIX = re.compile(r"^/[a-z]{2}(-[a-z]{2})?/")

INTENT = [
    ("comparison", 3, re.compile(r"(^|[-/])vs([-/]|$)|-vs-|comparison|compare", re.I)),
    ("alternative", 3, re.compile(r"alternative|alternatives|switch", re.I)),
    ("review", 2, re.compile(r"review|hands-on|tested", re.I)),
    ("commercial", 2, re.compile(r"best-|top-\d|pricing|cost|cheap|free-trial", re.I)),
    ("how-to", 1, re.compile(r"how-to|how-do|step-by-step|guide|tutorial|checklist", re.I)),
    ("informational", 1, re.compile(r"what-is|what-are|why-|tips|techniques|strategy|examples|ideas", re.I)),
]
# calendar weights: bottom-funnel pages have more at stake per visit
STAKE_W = {"comparison": 1.5, "alternative": 1.5, "review": 1.25, "commercial": 1.25}


def intent_of(url, keyword):
    s = (url + " " + (keyword or "")).lower()
    for label, weight, pat in INTENT:
        if pat.search(s):
            return label, weight
    return "other", 0


def band_of(pos):
    if pos is None or pos <= 0:
        return "unranked", 0
    if 5 <= pos <= 15:
        return "striking", 3
    if 1 <= pos < 5:
        return "top", 1
    if 16 <= pos <= 30:
        return "near", 2
    return "deep", 1


SKIP = re.compile(r"^/(pricing|about|about-us|contact|login|signin|sign-in|signup|sign-up|"
                  r"affiliate|terms|privacy|cart|checkout|account|app|careers|jobs|legal)\b", re.I)


def rewritable(url):
    path = re.sub(r"^https?://[^/]+", "", url).rstrip("/")
    return path not in ("", "/") and not SKIP.search(path)


def score_rows(header, rows, cmap, include_langs):
    if "url" not in cmap:
        sys.exit("Could not find a URL column. Pass --url-col.")
    iurl = header.index(cmap["url"])

    def get(r, field):
        if field in cmap and cmap[field] in header:
            i = header.index(cmap[field])
            return r[i] if i < len(r) else ""
        return ""

    out = []
    for r in rows:
        if iurl >= len(r):
            continue
        url = r[iurl].strip().strip('"')
        if not url:
            continue
        if not include_langs and LANG_PREFIX.match(re.sub(r"^https?://[^/]+", "", url)):
            continue
        traffic, pos = num(get(r, "traffic")), num(get(r, "position"))
        vol, value, prev = num(get(r, "volume")), num(get(r, "value")) / VALUE_DIV, num(get(r, "prev"))
        kw = get(r, "keyword").strip().strip('"')
        band, band_w = band_of(pos)
        intent, intent_w = intent_of(url, kw)
        rw = rewritable(url)
        rebound = prev > 0 and traffic < prev
        impact = vol if vol > 0 else traffic
        score = (band_w * 100 + intent_w * 20 + min(impact, 5000) / 100.0
                 + (10 if rebound else 0) + min(value, 2000) / 200.0 + (0 if rw else -1000))
        out.append({"url": url, "traffic": traffic, "position": pos, "volume": vol,
                    "value": value, "prev_traffic": prev, "top_keyword": kw, "band": band,
                    "intent": intent, "rewritable": rw, "rebound": rebound,
                    "score": round(score, 1)})
    return out


def protected_visits(t_month, decline, k):
    """Visits kept over 12 months if a page losing `decline` a year is refreshed
    in month k (1-12) and the refresh holds it level."""
    return t_month * (decline / 12.0) * (12 - k) * (13 - k) / 2.0


def build_calendar(scored, per_month, period, site_decline, start):
    pages = []
    for x in scored:
        if not x["rewritable"]:
            continue
        if not (x["traffic"] > 0 or (0 < x["position"] <= 30)):
            continue
        t_month = x["traffic"] / float(period)
        if x["prev_traffic"] > 0 and x["traffic"] < x["prev_traffic"]:
            d = min(0.6, max(site_decline, (x["prev_traffic"] - x["traffic"]) / x["prev_traffic"]))
        else:
            d = site_decline
        stake = t_month * d * STAKE_W.get(x["intent"], 1.0) * (1.2 if x["band"] == "striking" else 1.0)
        pages.append({"x": x, "T": t_month, "d": d, "stake": stake})
    pages.sort(key=lambda p: (-p["stake"], -p["x"]["score"]))
    pages = pages[: per_month * 12]
    today = dt.date.today().replace(day=1)
    rows, total, months = [], 0.0, []
    for m in range(12):
        slot = pages[m * per_month:(m + 1) * per_month]
        if not slot:
            break
        mi = today.month - 1 + start + m
        month = dt.date(today.year + mi // 12, mi % 12 + 1, 1)
        msum = 0.0
        for p in slot:
            prot = protected_visits(p["T"], p["d"], m + 1)
            msum += prot
            rows.append([month.strftime("%b %Y"), p["x"]["url"], p["x"]["top_keyword"],
                         int(round(p["x"]["position"])) or "", int(round(p["T"])),
                         f"{round(p['d'] * 100)}%", p["x"]["intent"], int(round(prot))])
        total += msum
        months.append((month.strftime("%b %Y"), len(slot), msum))
    return rows, months, total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--out", default="scored_candidates.csv")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--include-langs", action="store_true")
    ap.add_argument("--calendar", default="refresh_calendar.csv")
    ap.add_argument("--per-month", type=int, default=5)
    ap.add_argument("--period", type=int, default=0,
                    help="months of traffic the export covers (Ahrefs 1, Search Console usually 3)")
    ap.add_argument("--decline", type=float, default=0,
                    help="yearly decline %% for pages not refreshed; default is the site's own drop or 20")
    ap.add_argument("--start", type=int, default=1, help="months from now to start the calendar")
    ap.add_argument("--exclude", help="file of URLs or URL regexes to drop, one per line (off-topic pages)")
    for f in COLMAP:
        ap.add_argument("--" + f + "-col")
    a = ap.parse_args()

    header, rows, enc, delim = load_rows(a.path)
    cmap = auto_map(header)
    for f in COLMAP:
        v = getattr(a, f + "_col")
        if v:
            cmap[f] = v
    print(f"# encoding={enc} delimiter={'TAB' if delim == chr(9) else 'COMMA'} rows={len(rows)}")
    print(f"# headers found: {header}")
    print(f"# column mapping: {cmap}")
    global VALUE_DIV
    if cmap.get("traffic") == "sum_traffic" and cmap.get("value") == "value":
        VALUE_DIV = 100.0
        print("# Ahrefs API columns detected: traffic value converted from cents to dollars")
    if "position" not in cmap:
        print("# WARNING: no position column mapped. Pass --position-col; the 5-15 rule needs it.")

    scored = score_rows(header, rows, cmap, a.include_langs)
    if a.exclude:
        pats = [l.strip() for l in open(a.exclude, encoding="utf-8") if l.strip() and not l.startswith("#")]
        before = len(scored)
        scored = [x for x in scored if not any(p == x["url"] or re.search(p, x["url"]) for p in pats)]
        print(f"# excluded {before - len(scored)} pages listed in {a.exclude}")
    scored.sort(key=lambda x: -x["score"])
    cols = ["score", "band", "intent", "position", "traffic", "volume", "value",
            "prev_traffic", "rebound", "rewritable", "top_keyword", "url"]
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in scored:
            w.writerow({k: r[k] for k in cols})
    print(f"# wrote {len(scored)} scored rows to {a.out}\n")

    pool = [r for r in scored if r["band"] == "striking" and r["rewritable"]]
    note = "striking distance (positions 5-15)"
    if not pool:
        pool = [r for r in scored if r["band"] == "near" and r["rewritable"]]
        note = "FALLBACK: no 5-15 pages, showing positions 16-30"
    if not pool:
        pool = [r for r in scored if r["band"] in ("deep", "top") and r["rewritable"]]
        note = "FALLBACK: nothing in 5-30, showing the rest"
    print(f"## SHORTLIST POOL: {note}\n")
    hdr = "{:>6} {:>4} {:>9} {:>12} {:>7} {:>7}  url".format("score", "pos", "band", "intent", "traffic", "volume")
    print(hdr)
    print("-" * len(hdr))
    for r in pool[: a.top]:
        flag = " *rebound" if r["rebound"] else ""
        print("{:>6} {:>4} {:>9} {:>12} {:>7} {:>7}  {}{}".format(
            r["score"], int(r["position"]), r["band"], r["intent"], int(r["traffic"]),
            int(r["volume"]), r["url"], flag))

    # calendar
    traffic_head = cmap.get("traffic", "").lower()
    period = a.period or (3 if "click" in traffic_head else 1)
    content = [x for x in scored if x["rewritable"]]
    t = sum(x["traffic"] for x in content)
    pv = sum(x["prev_traffic"] for x in content)
    if a.decline:
        d_site, d_src = a.decline / 100.0, "set by user"
    elif pv > 0 and t < pv:
        d_site, d_src = max(0.05, min(0.6, (pv - t) / pv)), "the site's own drop vs the prior period"
    else:
        d_site, d_src = 0.20, "default 20% (no prior period in the export)"
    cal, months, total = build_calendar(scored, a.per_month, period, d_site, a.start)
    with open(a.calendar, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Month", "URL", "Top keyword", "Position", "Monthly traffic",
                    "Yearly decline used", "Intent", "Visits protected (12 mo, est.)"])
        w.writerows(cal)
    print(f"\n## REFRESH CALENDAR -> {a.calendar}")
    print(f"# traffic period assumed: {period} month(s); yearly decline: {round(d_site * 100)}% ({d_src})")
    for m, n, s in months:
        print(f"  {m}: {n} pages, ~{int(round(s))} visits protected")
    print(f"# total visits protected over 12 months (estimate): ~{int(round(total))}")
    if months:
        print(f"# the first month's batch protects ~{int(round(months[0][2]))}; the same pages left to month 12 would protect almost none")


if __name__ == "__main__":
    main()
