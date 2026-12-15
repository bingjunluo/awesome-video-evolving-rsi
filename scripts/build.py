#!/usr/bin/env python3
"""Build or check the local Video-RSI collection. No network or Git operations."""
import argparse
import calendar
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LABELS = {"harness": "Agent harness", "weights": "Model weights",
          "memory": "Reusable memory", "tools": "Tools & skills"}
INDEX_START = """# Self-Improvement in Video Understanding

Each row identifies the video task and what the method updates in response to feedback. Paper names link to arXiv. **Method** opens the relevant section. The first column also lists verified repositories, project pages, and plugins where available.

| Paper | Video task | What evolves |
| --- | --- | --- |
"""
PAPERS_HEADING = "## 📄 Papers"
INDEX_END = "\n[Paper list and project links](README.md#papers)\n"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def text(value):
    require(isinstance(value, str) and value.strip() == value and value
            and len(value.splitlines()) == 1, f"Expected one non-empty line, got {value!r}")
    return value


def url(value):
    parsed = urlsplit(text(value))
    require(parsed.scheme in ("https", "http") and parsed.hostname
            and not re.search(r'[\s<>"]', value), f"Invalid source URL {value}")
    return value


def as_date(value):
    day = date.fromisoformat(text(value))
    require(value == day.isoformat(), f"Expected YYYY-MM-DD, got {value}")
    return day


def doi_key(value):
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", text(value).casefold())
    require(re.fullmatch(r"10\.\d{4,9}/\S+", value), f"Invalid DOI {value}")
    return value


def validate(data):
    require(data["schema_version"] == 1, "Unknown catalog version")
    papers = data["papers"]
    require(isinstance(papers, list) and papers, "The catalog needs at least one record")
    seen = {}

    def unique(field, key, item):
        previous = seen.get((field, key))
        require(not previous, f"Duplicate {field} ({key}) in {previous} and {item}")
        seen[field, key] = item

    for i, p in enumerate(papers, 1):
        name = text(p["name"])
        item = f"#{i} {name}"
        ident = text(p["arxiv_id"])
        require(re.fullmatch(r"\d{2}(?:0[1-9]|1[0-2])\.\d{4,5}", ident),
                f"{item} needs an unversioned arXiv ID")
        unique("arXiv ID", ident, item)
        title_key = unicodedata.normalize("NFKC", text(p["title"])).casefold()
        title_key = "".join(c for c in title_key if c.isalnum())
        require(title_key, f"Missing title for {item}")
        unique("title", title_key, item)
        preprint = doi_key(p["arxiv_doi"])
        require(preprint == "10.48550/arxiv." + ident, f"Wrong arXiv DOI for {item}")
        unique("DOI", preprint, item)
        if p.get("publication_doi"):
            unique("DOI", doi_key(p["publication_doi"]), item)
            require(p.get("publication"), f"Missing publication evidence for {item}")
        require(isinstance(p["authors"], list) and p["authors"], f"Missing authors for {item}")
        for author in p["authors"]:
            text(author)
        require(as_date(p["submitted_on"]) <= as_date(p["added_on"]),
                f"{item} predates its submission")
        for field in ("name", "video_task", "what_evolves"):
            require("|" not in text(p[field]), f"Table separator in {item} / {field}")
        require(isinstance(p.get("other_targets", []), list), f"Invalid targets in {item}")
        tags = [p["primary_target"]] + p.get("other_targets", [])
        require(set(tags) <= LABELS.keys() and len(tags) == len(set(tags)),
                f"Unknown or repeated target for {item}")
        method = urlsplit(url(p["method_url"]))
        require(method.fragment, f"Link the exact method section for {item}")
        if method.hostname in {"arxiv.org", "www.arxiv.org"}:
            require(re.fullmatch("/html/" + re.escape(ident) + r"(?:v\d+)?", method.path),
                    f"Method URL points to another paper for {item}")
        for link in p["links"]:
            text(link["label"])
            url(link["url"])
            url(link["source"])
        pub = p.get("publication")
        if pub is not None:
            text(pub["type"])
            text(pub["label"])
            url(pub["source"])
    for entry in data["updates"]:
        as_date(entry["date"])
        unique("update date", entry["date"], "updates")
        text(entry["text"])
        require("{" not in re.sub(r"\{(?:total|added)\}", "", entry["text"]),
                "Unknown update placeholder")


def render_lists(data):
    papers = data["papers"]
    dates = Counter(p["added_on"] for p in papers)
    messages = {u["date"]: u["text"] for u in data["updates"]}
    updates = []
    for stamp in sorted(set(dates) | set(messages), reverse=True):
        n = dates[stamp]
        total = sum(count for day, count in dates.items() if day <= stamp)
        default = "Added {added} paper" + ("" if n == 1 else "s") + ", bringing the collection to {total} papers."
        message = messages.get(stamp, default).format(added=n, total=total)
        updates.append(f"- **{stamp}** — {message}")

    lines, rows = [], []
    for p in papers:
        paper = "https://arxiv.org/abs/" + p["arxiv_id"]
        links = [("Paper", paper)] + [(l["label"], l["url"]) for l in p["links"]]
        refs = " ".join(f"[\\[{label}\\]]({href})" for label, href in links)
        head = f"- {p['name']} {refs}\\"
        title = f"*{p['title']}*"
        pub = p.get("publication")
        if pub:
            title += f" · [{pub['label']}]({pub['source']})"
        authors = ", ".join(a.replace(" ", "&nbsp;") for a in p["authors"])
        lines.extend([head, f"  {title}\\", f"  {authors}"])
        first = f"[{p['name']}]({paper}) · [Method]({p['method_url']})"
        if p["links"]:
            first += "<br>" + " · ".join(f'[{l["label"]}]({l["url"]})' for l in p["links"])
        rows.append(f"| {first} | {p['video_task']} | {p['what_evolves']} |")
    listing = ("## 🔥 Updates\n\n" + "\n".join(updates) + '\n\n<a name="papers"></a>\n\n' + PAPERS_HEADING + "\n\n"
               + "\n".join(lines) + "\n\n[Paper index](papers.md)")
    index = INDEX_START + "\n".join(rows) + "\n" + INDEX_END
    return listing, index, max(set(dates) | set(messages))


def months(papers, latest):
    start = min(as_date(p["submitted_on"]) for p in papers)
    end = as_date(latest)
    out = []
    for m in range(start.year * 12 + start.month - 1, end.year * 12 + end.month):
        year, offset = divmod(m, 12)
        out.append(f"{year:04d}-{offset + 1:02d}")
    submitted = Counter(p["submitted_on"][:7] for p in papers)
    added = Counter(p["added_on"][:7] for p in papers)
    rows = ["| Month | First submitted to arXiv | Added to this list | List total |",
            "| --- | ---: | ---: | ---: |"]
    total = 0
    for m in out:
        total += added[m]
        rows.append(f"| {m} | {submitted[m]} | {added[m]} | {total} |")
    require(total == sum(submitted.values()) == len(papers), "Monthly totals do not match")
    rows.extend(["", f"Collection snapshot through **{latest}**."])
    return [(m, submitted[m]) for m in out], "\n".join(rows)


# The host may preload SVGs while the section is closed. Keep the first reveal,
# then highlight existing marks on a shared clock without resetting the data.
CYCLE_MS = 4600
START_MS = 2180


def chart_motion(targets_panel, points):
    """The unstyled SVG is the finished chart, including all labels."""
    if targets_panel:
        rules = """
@keyframes lightSlot {
  0%   { opacity:.14; stroke-width:13px }
  62%  { opacity:1; stroke-width:19.5px }
  100% { opacity:1; stroke-width:17px }
}
@keyframes sweepSlot {
  0%,20%,100% { stroke-width:17px; opacity:.88 }
  6% { stroke-width:23px; opacity:1 }
}
@keyframes orbit {
  from { transform:rotate(0deg) }
  to { transform:rotate(360deg) }
}
@keyframes emerge {
  from { opacity:0 }
  to { opacity:1 }
}
.slot { animation:lightSlot 270ms cubic-bezier(.25,.6,.4,1) both, sweepSlot CYCLEms ease-in-out infinite }
.orbit { transform-origin:106px 141px; animation:orbit CYCLEms STARTms linear infinite, emerge 240ms STARTms linear both }
"""
    else:
        # Reveal the line and the dashed last segment without altering their shape.
        rules = """
@keyframes draw {
  from { transform:scaleX(.0772727) }
  to   { transform:scaleX(.9272727) }
}
@keyframes hint {
  0%,86% { opacity:.15 }
  100%   { opacity:0 }
}
@keyframes place {
  0%   { opacity:.15; transform:scale(.62) }
  60%  { opacity:1; transform:scale(1.22) }
  100% { opacity:1; transform:scale(1) }
}
@keyframes soften {
  0%,100% { opacity:0 }
  5%,95%  { opacity:1 }
}
#reveal { transform-origin:0 0; animation:draw 1640ms 140ms linear both }
.hint { animation:hint 1900ms linear both }
.point { transform-box:fill-box; transform-origin:center; animation:place 300ms ease-out both }
"""
        if len(points) > 1:
            steps = [f"  {100*i/(len(points)-1):.6g}% {{ transform:translate({x:g}px,{y:g}px) }}"
                     for i,(x,y) in enumerate(points)]
            rules += "@keyframes track {\n" + "\n".join(steps) + "\n}\n"
            rules += (".cursor { animation:track 1640ms 140ms linear both,"
                      " soften 1640ms 140ms linear both }\n")
            rules += """
@keyframes pass {
  0%,100% { opacity:0 }
  5%,95% { opacity:1 }
}
.runner { animation:track CYCLEms STARTms linear infinite, pass CYCLEms STARTms linear infinite }
"""
    rules = rules.replace("CYCLEms", f"{CYCLE_MS}ms").replace("STARTms", f"{START_MS}ms")
    return ('<style>@media (prefers-reduced-motion: no-preference) {\n' + rules +
            '}\nsvg:target * {animation:none !important}</style>')


def chart(kind, dark, targets, series, stamp):
    """Render two theme-aware, independent panels so they can wrap on narrow screens."""
    if dark:
        bg, rule, ink, muted = "#111d26", "#2c414d", "#f0f6f8", "#aec2cd"
        teal, blue, gold, orange = "#58c2b7", "#88acde", "#e0be7b", "#f08a63"
    else:
        bg, rule, ink, muted = "#faf9f5", "#dae0dc", "#142a35", "#526871"
        teal, blue, gold, orange = "#167e78", "#527bb4", "#b68934", "#c65732"
    colors = (teal, blue, gold, orange)
    total = sum(targets.values())
    is_target = kind == "targets"
    series = series[-12:]
    title = "What evolves" if is_target else "First submitted to arXiv"
    desc = (", ".join(f"{label} {targets[key]}" for key, label in LABELS.items())
            if is_target else ", ".join(f"{m} ({n})" for m, n in series))
    accent = teal if is_target else orange
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="440" height="270" '
           'viewBox="0 0 440 270" id="still" role="img" aria-labelledby="title description">',
           f'<title id="title">{title}</title><desc id="description">{escape(desc)}</desc>',
           '<defs><linearGradient id="wash" x1="0" y1="0" x2="0" y2="1">',
           f'<stop offset="0" stop-color="{orange}" stop-opacity=".25"/>',
           f'<stop offset="1" stop-color="{orange}" stop-opacity=".015"/></linearGradient></defs>',
           f'<rect x=".7" y=".7" width="438.6" height="268.6" rx="14" fill="{bg}" '
           f'stroke="{rule}" stroke-width="1.4"/>',
           '<g font-family="Arial, Helvetica, sans-serif" style="font-variant-numeric:tabular-nums">']

    def label(x, y, value, size=14, color=None, weight=400, anchor="start", tracking=0, mono=False):
        face = ' font-family="Consolas, Courier New, monospace"' if mono else ''
        svg.append(f'<text x="{x:g}" y="{y:g}" fill="{color or ink}" font-size="{size}" '
                   f'font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{tracking}"'
                   f'{face}>{escape(str(value))}</text>')

    def stroke(d, color=rule, width=1, dash='', opacity=1, cap='round'):
        pattern = f' stroke-dasharray="{dash}"' if dash else ''
        svg.append(f'<path d="{d}" fill="none" stroke="{color}" opacity="{opacity}" '
                   f'stroke-width="{width}" stroke-linecap="{cap}" stroke-linejoin="round"{pattern}/>')

    def circle(x, y, r, fill, edge="none", width=1):
        svg.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{fill}" '
                   f'stroke="{edge}" stroke-width="{width}"/>')

    label(22, 35, "01" if is_target else "02", 15, accent, 700, tracking=1, mono=True)
    label(49, 35, "//", 15, accent, 700, tracking=-1, mono=True)
    label(76, 36, title, 20, ink, 700, tracking=-.4)
    # Reuse the small time ruler from the banner as a header detail.
    for j in range(13):
        x = 356 + j * 5
        major = j % 6 == 0
        stroke(f"M{x} 35v-{12 if major else (7 if j%3==0 else 4)}",
               accent if major else muted, 1.6 if major else 1, opacity=1 if major else .55)
    stroke("M22 53H418")
    stroke("M22 53H63", accent, 2)
    pts = []

    def animate_slot(index, slots):
        delay = round(100 + 1610 * index / max(1, slots - 1))
        phase = round(START_MS + CYCLE_MS * ((index + .5) / slots - .06))
        svg[-1] = svg[-1].replace('/>', f' class="slot" style="animation-delay:{delay}ms,{phase}ms"/>')

    if is_target:
        # A discrete band for small collections. Continuous proportional sectors
        # take over when the slots would be too small to distinguish.
        cx, cy, radius = 106, 141, 67
        slotted = total <= 72

        def point(angle):
            a = math.radians(angle-90)
            return f"{cx+radius*math.cos(a):.3f} {cy+radius*math.sin(a):.3f}"

        pos = 0
        for j, (key, name) in enumerate(LABELS.items()):
            count = targets[key]
            step = 360 / total
            if count:
                gap = min(step * .30, 3.2)
                if slotted:
                    gap = min(step * .36, 3.7)
                    seam = min(step * .14, 1.30)
                    for k in range(count):
                        start = (pos+k)*step + (gap if k==0 else seam)/2
                        end = (pos+k+1)*step - (gap if k+1==count else seam)/2
                        stroke(f"M{point(start)} A67 67 0 0 1 {point(end)}", colors[j], 17, cap="butt")
                        animate_slot(pos+k, total)
                elif count == total:
                    circle(cx, cy, radius, "none", colors[j], 17)
                else:
                    start, end = pos*step+gap/2, (pos+count)*step-gap/2
                    stroke(f"M{point(start)} A67 67 0 {int(end-start>180)} 1 {point(end)}",
                           colors[j], 17, cap="butt")
                if not slotted:
                    animate_slot(pos, total)
                pos += count
            y = 84 + 38*j
            if j:
                stroke(f"M213 {y-19}H416", rule)
            svg.append(f'<rect x="213" y="{y-5}" width="10" height="10" rx="2.4" fill="{colors[j]}"/>')
            label(233, y+5.5, name, 15.3, ink, 500, tracking=-.22)
            label(416, y+6, count, 18 if count<100 else 15, ink, 700, "end")
        svg.append('<g class="orbit" opacity="0">')
        # A slim running index outside the segments never covers the total.
        stroke("M66 70.566 A81 81 0 0 1 106 60", muted, 1.45, opacity=.68)
        circle(cx, 60, 3.1, ink, bg, 1.25)
        svg.append('</g>')
        circle(cx, cy, 53, "none", rule, .9)
        label(cx, cy+5, total, 41 if total<100 else 34, ink, 700, "middle", -1)
        label(cx, cy+25, "PAPERS", 11.8, muted, 700, "middle", 1.5, True)
        stroke("M22 227H418")
        label(22, 253, "Primary update target", 14, muted)
        label(416, 253, "1 segment = 1 paper" if slotted else "1 target per paper",
              13.4, teal, 600, "end")
    else:
        last = as_date(stamp)
        partial = last.day < calendar.monthrange(last.year, last.month)[1]
        peak = max([n for _, n in series]+[1])
        pts = [(34 + j*372/(len(series)-1) if len(series)>1 else 220,
                179 - 91*n/peak) for j,(_,n) in enumerate(series)]
        for y in (88, 133.5):
            stroke(f"M26 {y}H414", rule, 1, "2 5")
        stroke("M26 179H414", rule, 1.2)
        if len(pts)>1:
            svg.append('<defs><clipPath id="trail" clipPathUnits="userSpaceOnUse">'
                       '<rect id="reveal" width="440" height="270"/></clipPath></defs>')
            path = "M" + " L".join(f"{x:g} {y:g}" for x,y in pts)
            svg.append('<g clip-path="url(#trail)">')
            svg.append(f'<path d="{path} L{pts[-1][0]:g} 179 L{pts[0][0]:g} 179 Z" fill="url(#wash)"/>')
            start_paths = len(svg)
            for j, ((x,y),(a,b)) in enumerate(zip(pts,pts[1:])):
                dashed = partial and j==len(pts)-2
                stroke(f"M{x:g} {y:g}L{a:g} {b:g}", orange, 2.6, "3 5" if dashed else "")
            hint = "".join(svg[start_paths:])
            svg.extend(["</g>", f'<g opacity="0" class="hint">{hint}</g>'])
        for j, ((month,n),(x,y)) in enumerate(zip(series,pts)):
            part = partial and j==len(series)-1
            if n:
                stroke(f"M{x:g} {y+5:g}V179", orange, 1, "2 4", .28)
            delay = round(80+1640*j/max(1,len(pts)-1))
            svg.append(f'<g class="point" style="animation-delay:{delay}ms">')
            if part:
                svg.append(f'<circle cx="{x:g}" cy="{y:g}" r="10" fill="{orange}" opacity=".14"/>')
                circle(x,y,4.8,bg,orange,2.3)
            else:
                circle(x,y,4.9,orange,bg,1.7)
            svg.append('</g>')
            label(x,y-13,n,15.5 if len(series)<10 else 13.5,
                  orange if part else ink,700,"middle")
            label(x,209,calendar.month_abbr[int(month[5:])],14 if len(series)<10 else 12,
                  orange if part else muted,600 if part else 400,"middle")
        if len(pts)>1:
            svg.append('<g class="cursor" opacity="0">')
            circle(0, 0, 9, orange+"33")
            circle(0, 0, 4.3, orange, bg, 1.3)
            svg.append('</g>')
            svg.append('<g class="runner" opacity="0">')
            circle(0, 0, 10, orange+"38")
            circle(0, 0, 5.4, orange, bg, 1.35)
            circle(0, 0, 2.2, "#fffbf1")
            svg.append('</g>')
        stroke("M22 227H418")
        start=as_date(series[0][0]+"-01")
        label(22,253,f"{start:%b %Y} – {last:%d %b %Y}",14,muted)
        if partial:
            stroke("M284 248h22", orange, 2.2, "3 4")
            circle(310,248,3.4,bg,orange,1.8)
            label(416,253,"Partial month",14,orange,600,"end")
        else:
            label(416,253,"Monthly counts",14,muted,500,"end")
    svg.insert(2, chart_motion(is_target, pts))
    svg.extend(["</g>", "</svg>"])
    return "\n".join(svg) + "\n"


def replace_block(s, tag, body):
    start, end = f"<!-- catalog:{tag} -->", f"<!-- /catalog:{tag} -->"
    require(s.count(start) == s.count(end) == 1 and s.index(start) < s.index(end),
            f"Check the {tag} markers")
    return s.split(start)[0] + start + "\n" + body + "\n" + end + s.split(end)[1]


def target_guide(papers):
    """Keep the original ordering within each group and count a paper once."""
    lines = ["## Browse by update target", "",
             "Select a paper to open its method section. Counts use the primary target only. "
             "Related papers have a different primary target.", ""]
    for key, name in LABELS.items():
        main = []
        related = []
        for paper in papers:
            link = f"[{paper['name']}]({paper['method_url']})"
            if paper["primary_target"] == key:
                main.append(link)
            elif key in paper.get("other_targets", []):
                related.append(link)
        lines.extend([f"### {name} · {len(main)}", "",
                      " · ".join(main) or "No papers in this group yet.", ""])
        if related:
            lines.extend(["**Related**  " + " · ".join(related), ""])
    return "\n".join(lines).rstrip()


def stats_markup(targets, series, stamp):
    by_type = ", ".join(f"{v} {targets[k]}" for k,v in LABELS.items())
    by_month = ", ".join(f"{m} ({n})" for m,n in series[-12:])
    def panel(kind, alt):
        return (f'<picture>\n'
                f'  <source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="assets/{kind}-dark.svg#still">\n'
                f'  <source media="(prefers-reduced-motion: reduce)" srcset="assets/{kind}-light.svg#still">\n'
                f'  <source media="(prefers-color-scheme: dark)" srcset="assets/{kind}-dark.svg">\n'
                f'  <img src="assets/{kind}-light.svg" width="440" loading="lazy" alt="{escape(alt)}">\n'
                f'</picture>')
    return f"""<details>
<summary><strong>Statistics</strong></summary>
<br>
<p align="center">
{panel("targets", "Primary update targets. " + by_type + ".")}
{panel("submissions", "First arXiv submissions among listed papers through " + stamp + ". " + by_month + ".")}
</p>
<p align="center"><a href="data/README.md#browse-by-update-target">Browse by target</a> · <a href="data/README.md#monthly-counts">Monthly counts</a> · <a href="data/README.md">Counting rules</a> · <a href="data/papers.json">Paper data (JSON)</a></p>
</details>"""


def build(data):
    validate(data)
    papers = data["papers"]
    listing, index, latest = render_lists(data)
    targets = Counter(p["primary_target"] for p in papers)
    series, month_text = months(papers, latest)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    notes = (ROOT / "data/README.md").read_text(encoding="utf-8")
    notes = replace_block(notes, "targets", target_guide(papers))
    readme = replace_block(readme, "stats", stats_markup(targets, series, latest))
    readme = replace_block(readme, "list", listing)
    for start, pattern, value in [
        ("img.shields.io/badge/Papers-", r"\d+", str(len(papers))),
        ('alt="Papers ', r"\d+", str(len(papers))),
        ("img.shields.io/badge/Updated-", r"\d{4}--\d\d--\d\d", latest.replace("-", "--")),
        ('alt="Updated ', r"\d{4}-\d\d-\d\d", latest),
    ]:
        readme, n = re.subn(re.escape(start) + pattern, lambda _: start+value, readme)
        require(n == 1, f"Expected one badge matching {start}")

    lines = readme.split(PAPERS_HEADING + "\n\n")[1].split("\n\n[Paper index]")[0].splitlines()
    rows = [s for s in index.splitlines() if s.startswith("|")]
    require(len(lines) == 3*len(papers) and len(rows) == len(papers)+2,
            "Check the paper count and the two list formats")
    for i, p in enumerate(papers):
        a, b, c = lines[3*i:3*i+3]
        key = "/abs/" + p["arxiv_id"] + ")"
        for link in p["links"]:
            dest = "(" + link["url"] + ")"
            require(dest in a and dest in rows[i+2].split("|")[1],
                    f"Missing resource link for {p['name']}")
        require(a.startswith("- ") and a.endswith("\\") and b.endswith("\\")
                and c.startswith("  ") and key in a and key in rows[i+2]
                and rows[i+2].count("|") == 4, f"Invalid entry for {p['name']}")
    result = {"README.md": readme, "papers.md": index,
              "data/README.md": replace_block(notes, "months", month_text)}
    for kind in ("targets", "submissions"):
        for mode in ("light", "dark"):
            result[f"assets/{kind}-{mode}.svg"] = chart(kind, mode == "dark", targets, series, latest)
    for path in re.findall(r'(?:src|srcset|href)="((?:assets/|data/)[^"#]+)', readme):
        require(path in result or (ROOT/path).is_file(), f"Missing asset or data file {path}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check for stale content without writing")
    args = parser.parse_args()
    data = json.loads((ROOT / "data/papers.json").read_text(encoding="utf-8"))
    files = build(data)
    changed = []
    for name, content in files.items():
        path = ROOT / name
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            changed.append(name)
            if not args.check:
                path.write_bytes(content.encode("utf-8"))
    if changed:
        print(("Stale" if args.check else "Updated") + " files", ", ".join(changed))
        if args.check:
            print("Run python3 scripts/build.py and review the changes.", file=sys.stderr)
            return 1
    print(f"OK · {len(data['papers'])} unique papers · 3 lines per paper · 3 index columns")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        print("Catalog error:", e, file=sys.stderr)
        sys.exit(1)
