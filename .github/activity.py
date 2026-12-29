"""Build four self-contained profile images from public GitHub data."""
from collections import Counter
from datetime import date, timedelta
from html import escape
import json
from math import dist
from pathlib import Path
import re
import sys
from urllib.request import urlopen

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)


def fetch(url):
    with urlopen(url, timeout=35) as response:
        return response.read().decode()


repos = []
page = 1
while True:
    batch = json.loads(fetch(f"https://api.github.com/users/Aryan1736/repos?per_page=100&page={page}"))
    repos.extend(r for r in batch if not r["fork"] and not r["private"])
    if len(batch) < 100:
        break
    page += 1

calendar = fetch("https://github.com/users/Aryan1736/contributions")
days = {}
for tag in re.findall(r'<td\b[^>]*data-date="[^"]+"[^>]*>', calendar):
    fields = dict(re.findall(r'data-(date|level)="([^"]+)"', tag))
    days[date.fromisoformat(fields["date"])] = int(fields["level"])
if not repos or len(days) < 350 or len(days) != (max(days) - min(days)).days + 1:
    raise ValueError("Incomplete public data")


def svg(name, title, w, h, body):
    (out / (name + ".svg")).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f'<title>{escape(title)}</title>\n{body}\n</svg>', encoding="utf8")


def label(x, y, value, color="#d2e2f4", size=15, anchor="start", mono=False):
    font = "Consolas,monospace" if mono else "Arial,sans-serif"
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
            f'font-family="{font}" font-size="{size}">{escape(str(value))}</text>\n')


def card(title, caption):
    return ('<rect x=".5" y=".5" width="409" height="187" rx="13" fill="#0b1a2e" stroke="#294562"/>'
            + label(21, 31, title, "#5ef2d6", 16, mono=True)
            + label(21, 170, caption, "#a9c1d9", 14))


# Match tooltip counts to their day IDs. Calendar color levels are not counts.
tips = {key: int(n.replace(",", "")) if n != "No" else 0
        for key, n in re.findall(r'<tool-tip\b[^>]*\bfor="([^"]+)"[^>]*>\s*(No|[\d,]+) contributions? on ', calendar)}
counts = {}
for tag in re.findall(r'<td\b[^>]*data-date="[^"]+"[^>]*>', calendar):
    key = re.search(r'\bid="([^"]+)"', tag)
    day = date.fromisoformat(re.search(r'data-date="([^"]+)"', tag)[1])
    if key and key[1] in tips:
        counts[day] = tips[key[1]]

window = [max(days) - timedelta(days=n) for n in range(365)]
active = sum(days[d] > 0 for d in window)
metrics = [("Public repos", len(repos)), ("Active days", active)]
if all(d in counts and (counts[d] > 0) == (days[d] > 0) for d in window):
    metrics.insert(1, ("Contributions", sum(counts[d] for d in window)))
body = card("GITHUB  /  OVERVIEW", "Non-fork repos · 365 days through " + max(days).isoformat())
# Show recent activity as 12 weekly counts of days with contributions.
points = []
for i in range(12):
    n = sum(days[d] > 0 for d in window[7*(11-i):7*(12-i)])
    points.append(f"{268+i*11},{37-n*3}")
body += f'<polyline points="{" ".join(points)}" fill="none" stroke="#58a6ff" stroke-width="2"><title>Active days per week, last 12 weeks</title></polyline>'
for i, (key, value) in enumerate(metrics):
    x = round(410*(i+.5)/len(metrics))
    if i:
        sep = round(410*i/len(metrics))
        body += f'<path d="M{sep} 66v62" stroke="#274664"/>'
    body += label(x, 98, f"{value:,}", "#f0f6fc", 34, "middle", True) + label(x, 125, key, "#b8d5ef", 16, "middle")
svg("stats", "Public GitHub activity", 410, 188, body)

languages = Counter(r["language"] for r in repos if r["language"])
body = card("LANGUAGES  /  TOP FOUR", "Public non-fork repos by primary language")
for i, (name, count) in enumerate(languages.most_common(4)):
    y = 60 + i*26
    color = ["#5ef2d6", "#58a6ff", "#b19aff", "#22d3ee"][i]
    end = 165 + round(181*count/max(languages.values()))
    body += label(21, y, name, size=15) + label(388, y, count, color, 16, "end", True)
    body += (f'<path d="M165 {y-5}H346" stroke="#223e58" stroke-width="4"/>'
             f'<path d="M165 {y-5}H{end}" stroke="{color}" stroke-width="4"/>'
             f'<circle cx="{end}" cy="{y-5}" r="5" fill="{color}"/>')
svg("languages", "Top primary languages by repository count", 410, 188, body)



def snake(name, color, palette):
    # Alternate direction by week, visiting each active day in order along the route.
    start = min(days) - timedelta(days=(min(days).weekday() + 1) % 7)
    route = [(-1, 3)]
    cells = []
    outline = "#243241" if name == "snake-dark" else "#d8e5ee"
    for week in range((max(days) - start).days // 7 + 1):
        for row in (range(7) if week % 2 == 0 else reversed(range(7))):
            day = start + timedelta(days=week * 7 + row)
            if day not in days:
                continue
            level = days[day]
            if level:
                route.append((week, row))
            cells.append(f'<rect x="{week*16+2}" y="{row*16+2}" width="12" height="12" rx="3" stroke="{outline}" fill="{palette[level]}"/>')
    route.append((week + 1, 3))
    # Constant speed even where weeks have no contributions.
    lengths = [0.0]
    for previous, current in zip(route, route[1:]):
        lengths.append(lengths[-1] + dist(previous, current))
    frames = "".join(f"{lengths[i]*100/lengths[-1]:.3f}%{{transform:translate({16*x}px,{16*y}px)}}" for i, (x, y) in enumerate(route))
    style = ("<style>.trail{transform:translateX(-16px)}@media(prefers-reduced-motion:no-preference){.trail{animation:move 28s linear infinite}"
             "@keyframes move{" + frames + "}}</style>")
    trail = "".join(f'<rect class="trail" x="1" y="1" width="14" height="14" rx="5" fill="{color}" opacity="{1-i*.12:.2f}" style="animation-delay:{i*.165:.2f}s"/>' for i in reversed(range(7)))
    svg(name, "Aryan1736 contribution calendar, snake follows active days", (week+1)*16, 112,
        style + "\n".join(cells) + '<g>' + trail + '</g>')


snake("snake-dark", "#5ef2d6", ["#0d1117", "#10324a", "#145a72", "#168ba0", "#22d3ee"])
snake("snake", "#633ac7", ["#e6edf4", "#a2e8ed", "#48c7d4", "#118aa5", "#10567f"])
