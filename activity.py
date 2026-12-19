import json
import sys
from pathlib import Path

calendar = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = calendar["weeks"]
width = len(weeks) * 16 + 48
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="192" viewBox="0 0 {width} 192">',
       '<rect width="100%" height="100%" rx="16" fill="#1e1e2e"/>',
       f'<text x="25" y="36" font-family="monospace" font-size="17" fill="#cdd6f4">{calendar["totalContributions"]} contributions · past year</text>']
palette = ["#313244", "#585b70", "#89b4fa", "#b4befe", "#cba6f7", "#f5c2e7"]
path = []
for i, week in enumerate(weeks):
    days = week["contributionDays"]
    for day in days[::-1] if i % 2 else days:
        x, y = 24 + i * 16, 57 + day["weekday"] * 16
        color = palette[min(day["contributionCount"].bit_length(), 5)]
        path.append(f"{x},{y}")
        svg.append(f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="{color}"/>')

for i in reversed(range(7)):
    color = "#f5e0dc" if i == 0 else "#a6e3a1"
    svg.append(f'<rect width="12" height="12" rx="5" fill="{color}" opacity="{1-i/10}">'
               f'<animateMotion path="M{" L".join(path)}" begin="{i*.08}s" dur="{len(path)*.08}s" repeatCount="indefinite"/></rect>')
svg.append("</svg>")
Path("assets/activity.svg").write_text("\n".join(svg))
