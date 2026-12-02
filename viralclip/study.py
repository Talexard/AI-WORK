"""Study what does numbers: pull view counts for many videos (search results,
channels, playlists) and find which topics, title styles and lengths
over-perform.

    python -m viralclip.study "ytsearch150:blueface" "ytsearch100:blueface chrisean" -o study_blueface
    python -m viralclip.study "https://www.youtube.com/@SomeClipChannel/shorts" -o study_channel

Only metadata is fetched (no video downloads), so it's fast.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import shutil
import statistics as st
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

STOP = set("""a an the and or of to in on for with at by from is are was were be been it its
his her he she they them this that these those i you we my your our me us as but if so not no
do does did has have had what why how when who about after before into out up over vs ft feat
full part interview episode ep podcast show official video live clip clips new""".split())

DEFAULT_THEMES = {
    "chrisean / relationship": r"chrisean|girlfriend|gf\b|relationship|toxic|baby ?mama|bm\b|jaidyn|wife|marry|cheat",
    "prison / legal": r"prison|jail|locked|cell|court|judge|arrest|probation|release|fresh out",
    "family (mom/dad/kids)": r"\bmom|mother|\bdad\b|father|kids?\b|son\b|daughter|family|grandma",
    "money / flex": r"money|million|rich|broke|paid|bag|chain|car|house|net worth|\$\d",
    "beef / diss / fight": r"beef|diss|fight|punch|jump|slap|brawl|beat|threat|smoke|vs\b|clap back",
    "exposed / confession / truth": r"expose|confess|truth|admit|reveal|secret|real reason|finally",
    "walk out / heated": r"walk(s|ed)? out|storm|heated|argu|kicked out|leave|mad|angry|snap",
    "funny / wild": r"funny|hilarious|wild|crazy|insane|lol|😂|💀|cringe|awkward",
    "emotional": r"cr(y|ies|ied|ying)|emotional|tears|sad|breaks down|heartbreak",
    "other celebs": r"drake|cardi|offset|soulja|nle|jake paul|6ix9ine|tekashi|kai cenat|adin|akademiks|wack",
}


def fetch(sources: list[str], limit: int | None) -> list[dict]:
    base = ["yt-dlp", "--flat-playlist", "--ignore-errors", "-J"]
    if not shutil.which("deno") and shutil.which("node"):
        base += ["--js-runtimes", "node"]
    if limit:
        base += ["--playlist-end", str(limit)]
    seen, out = set(), []
    for s in sources:
        print(f"  fetching {s} …", flush=True)
        r = subprocess.run(base + [s], capture_output=True, text=True)
        if r.returncode != 0 and not r.stdout.strip():
            print("    failed:", r.stderr.strip().splitlines()[-1:] or "?")
            continue
        data = json.loads(r.stdout)
        for e in data.get("entries") or []:
            if not e or not e.get("id") or e["id"] in seen or e.get("view_count") is None:
                continue
            seen.add(e["id"])
            out.append({
                "id": e["id"], "title": e.get("title") or "", "views": int(e["view_count"]),
                "duration": e.get("duration"), "channel": e.get("channel") or e.get("uploader") or "",
                "url": e.get("url") or f"https://www.youtube.com/watch?v={e['id']}",
                "source": s,
            })
    return out


def length_bucket(d) -> str:
    if d is None:
        return "unknown"
    if d <= 60:
        return "≤60s (Shorts)"
    if d <= 180:
        return "1–3 min"
    if d <= 600:
        return "3–10 min"
    if d <= 1800:
        return "10–30 min"
    return "30 min+"


def title_style(t: str) -> list[str]:
    tags = []
    if re.search(r"[\U0001F300-\U0001FAFF]", t):
        tags.append("emoji")
    if sum(w.isupper() and len(w) > 2 for w in t.split()) >= 1:
        tags.append("CAPS word")
    if "?" in t:
        tags.append("question")
    if "!" in t:
        tags.append("exclamation")
    if re.search(r"[\"“”']", t):
        tags.append("quote")
    if re.search(r"\(part \d+\)|part \d+", t, re.I):
        tags.append("'Part N' series")
    if re.search(r"\bon\b \w+ing\b|\btalks?\b|\bexplains?\b|\breveals?\b|\bsays?\b", t, re.I):
        tags.append("'X on/says/reveals' format")
    if len(t) <= 45:
        tags.append("short title (≤45 chars)")
    return tags


def lift_table(groups: dict[str, list[int]], overall_median: float, min_n: int = 3):
    rows = []
    for k, v in groups.items():
        if len(v) >= min_n:
            m = st.median(v)
            rows.append((k, len(v), int(m), m / overall_median if overall_median else 0))
    return sorted(rows, key=lambda r: r[3], reverse=True)


def analyse(items: list[dict], themes: dict[str, str]) -> dict:
    views = [i["views"] for i in items]
    med = st.median(views) if views else 0
    by_theme, by_len, by_style, by_word, by_channel = (defaultdict(list) for _ in range(5))
    for i in items:
        t = i["title"]
        i["themes"] = [k for k, rx in themes.items() if re.search(rx, t, re.I)]
        for k in i["themes"] or ["(no theme)"]:
            by_theme[k].append(i["views"])
        by_len[length_bucket(i["duration"])].append(i["views"])
        for s in title_style(t):
            by_style[s].append(i["views"])
        for w in set(re.findall(r"[a-z0-9']+", t.lower())):
            if w not in STOP and len(w) > 2 and not w.isdigit():
                by_word[w].append(i["views"])
        by_channel[i["channel"]].append(i["views"])
    return {
        "n": len(items), "median_views": med,
        "themes": lift_table(by_theme, med),
        "lengths": lift_table(by_len, med, 2),
        "styles": lift_table(by_style, med),
        "words": lift_table(by_word, med, 4)[:25],
        "channels": sorted(((c, len(v), sum(v)) for c, v in by_channel.items()),
                           key=lambda r: r[2], reverse=True)[:15],
        "top": sorted(items, key=lambda i: i["views"], reverse=True)[:30],
    }


def fmt(n: float) -> str:
    return f"{n/1e6:.1f}M" if n >= 1e6 else f"{n/1e3:.0f}K" if n >= 1e3 else str(int(n))


def report(a: dict, title: str) -> str:
    L = [f"# Study: {title}", "",
         f"{a['n']} videos analysed · median {fmt(a['median_views'])} views. "
         "**Lift** = that group's median views ÷ overall median (2.0× = twice as many views).", ""]

    def table(head, rows, f):
        L.extend([f"| {' | '.join(head)} |", "|" + "---|" * len(head)])
        L.extend("| " + " | ".join(f(r)) + " |" for r in rows)
        L.append("")

    L.append("## Topics that do numbers")
    table(["Topic", "Videos", "Median views", "Lift"], a["themes"],
          lambda r: [r[0], str(r[1]), fmt(r[2]), f"{r[3]:.2f}×"])
    L.append("## Length")
    table(["Length", "Videos", "Median views", "Lift"], a["lengths"],
          lambda r: [r[0], str(r[1]), fmt(r[2]), f"{r[3]:.2f}×"])
    L.append("## Title style")
    table(["Style", "Videos", "Median views", "Lift"], a["styles"],
          lambda r: [r[0], str(r[1]), fmt(r[2]), f"{r[3]:.2f}×"])
    L.append("## Title words with the biggest lift (≥4 videos)")
    table(["Word", "Videos", "Median views", "Lift"], a["words"],
          lambda r: [r[0], str(r[1]), fmt(r[2]), f"{r[3]:.2f}×"])
    L.append("## Channels (total views in sample)")
    table(["Channel", "Videos", "Total views"], a["channels"],
          lambda r: [r[0] or "?", str(r[1]), fmt(r[2])])
    L.append("## Top 30 videos")
    table(["Views", "Length", "Title", "Channel"], a["top"],
          lambda i: [fmt(i["views"]), length_bucket(i["duration"]),
                     f"[{i['title'].replace('|', '/')}]({i['url']})", i["channel"]])
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("sources", nargs="*", help="ytsearchN:query, channel /videos or /shorts URLs, playlists")
    ap.add_argument("-o", "--out", default="study_out")
    ap.add_argument("--limit", type=int, help="max videos per channel/playlist")
    ap.add_argument("--themes", help="JSON file of {theme: regex} to replace the defaults")
    ap.add_argument("--title", default="")
    ap.add_argument("--exclude", default=r"official (music )?video|official audio|lyric|\(audio\)|visuali[sz]er|music video",
                    help="regex: drop titles matching this (default drops music videos)")
    ap.add_argument("--from-csv", help="re-analyse a previous videos.csv instead of fetching")
    a = ap.parse_args(argv)
    themes = json.loads(Path(a.themes).read_text()) if a.themes else DEFAULT_THEMES
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.from_csv:
        with open(a.from_csv, encoding="utf-8") as f:
            items = [{**r, "views": int(r["views"]),
                      "duration": float(r["duration"]) if r["duration"] else None}
                     for r in csv.DictReader(f)]
    else:
        items = fetch(a.sources, a.limit)
    if a.exclude:
        before = len(items)
        items = [i for i in items if not re.search(a.exclude, i["title"], re.I)]
        print(f"  excluded {before - len(items)} (music videos etc.)")
    if not items:
        raise SystemExit("No videos found.")
    an = analyse(items, themes)
    (out / "report.md").write_text(report(an, a.title or ", ".join(a.sources)), encoding="utf-8")
    with open(out / "videos.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["views", "duration", "title", "channel", "themes", "url"],
                           extrasaction="ignore")
        w.writeheader()
        for i in sorted(items, key=lambda i: i["views"], reverse=True):
            w.writerow({**i, "themes": "; ".join(i["themes"])})
    (out / "analysis.json").write_text(json.dumps(an, indent=2, ensure_ascii=False, default=str))
    print(f"{len(items)} videos → {out / 'report.md'}")


if __name__ == "__main__":
    main()
