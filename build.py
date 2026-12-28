#!/usr/bin/env python3
"""Turn searches.csv into redirect pages: <level>/<slug>/index.html, plus index.html.

To change a search: edit its url in searches.csv, run `python3 build.py`, upload again.
Keep level and slug the same so links already in the guide keep working.
"""
import csv
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = {
    "54": ("Oro's Sacrifice", "Up to 30 exalted, items you can wear at level 54"),
    "61": ("Chernobog's Pillar", "Up to 60 exalted, items you can wear at level 61"),
    "80": ("Early Maps", "Up to 300 exalted, items you can wear at level 80"),
    "87": ("Entry Setup", "Up to 1,500 exalted"),
    "90": ("MeatCrayon Live", "Up to 4,500 exalted"),
    "96": ("Endgame", "No price limit"),
    "100": ("Dream", "No price limit, mostly corrupted items"),
}

REDIRECT = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{t}</title>
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="0;url={u}"></head>
<body><p>Opening the trade site: <a href="{u}">{t}</a></p></body></html>
"""

INDEX = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Infernal Step trade searches</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#170b09);--ink:light-dark(#2a0f0a,#ffe9dc);--red:light-dark(#b5200a,#ff8a62);--line:light-dark(#f0cdbd,#4a2017)}}
body{{margin:0 auto;max-width:760px;padding:32px 16px 48px;background:var(--bg);color:var(--ink);font:17px/1.5 system-ui,sans-serif}}
h1{{line-height:1.1;margin:0 0 12px}}h2{{margin:40px 0 0}}h2+p{{margin:2px 0 10px}}
table{{width:100%;border-collapse:collapse}}th,td{{text-align:left;padding:10px 8px;border-bottom:1px solid var(--line)}}a{{color:var(--red)}}
</style></head><body>
<h1>Infernal Step trade searches</h1>
<p>Every search is Instant Buyout. On the trade site, click <b>Sum</b> under any item to put the best ones first. The score doesn't know your resistances or attributes, so check those before you buy.</p>
{body}
<p><small>Fan-made. Not affiliated with Grinding Gear Games.</small></p>
</body></html>
"""

rows = list(csv.DictReader(open(HERE / "searches.csv", newline="", encoding="utf-8")))
levels = {}
for r in rows:
    if not r["url"].startswith("https://www.pathofexile.com/trade2/"):
        raise SystemExit(f"Not a trade link: level {r['level']} {r['slug']}")
    d = HERE / r["level"] / r["slug"]
    d.mkdir(parents=True, exist_ok=True)
    title = f"Level {r['level']} {r['slot'].lower()}: {r['item']}"
    (d / "index.html").write_text(REDIRECT.format(t=escape(title), u=escape(r["url"])), encoding="utf-8")
    levels.setdefault(r["level"], []).append(r)

body = ""
for lv, rs in levels.items():
    name, note = NAMES.get(lv, ("", ""))
    cells = "".join(
        f'<tr><td>{escape(r["slot"])}</td><td>{escape(r["item"])}</td>'
        f'<td><a href="{lv}/{r["slug"]}/">Search</a></td></tr>\n' for r in rs)
    body += (f'<h2 id="lv-{lv}">Level {lv}: {escape(name)}</h2><p>{escape(note)}</p>\n'
             f"<table><thead><tr><th>Slot</th><th>Item</th><th>Trade</th></tr></thead><tbody>\n{cells}</tbody></table>\n")
(HERE / "index.html").write_text(INDEX.format(body=body), encoding="utf-8")
(HERE / ".nojekyll").touch()
print(f"Built {len(rows)} redirects")
