"""Draw assets/contributions.svg from the GitHub contribution calendar.

Needs GITHUB_TOKEN and PROFILE_LOGIN. Standard library only.
"""
import json
import os
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"
QUERY = """query($login: String!) { user(login: $login) { contributionsCollection {
  contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }"""
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def fetch(login, token):
    """Return the last 12 months as [("2026-01", count), ...], oldest first."""
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-readme"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        raise SystemExit(f"GitHub API error: {body['errors']}")
    calendar = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    totals = {}
    for week in calendar["weeks"]:
        for day in week["contributionDays"]:
            month = day["date"][:7]
            totals[month] = totals.get(month, 0) + day["contributionCount"]
    return sorted(totals.items())[-12:]


def draw(data, noun="contributions"):
    width, height, left, right, top, bottom = 1000, 340, 70, 950, 96, 280
    peak = max(1, max(count for _, count in data))
    step = (right - left) / max(1, len(data) - 1)
    points = [
        (left + i * step, bottom - count / peak * (bottom - top))
        for i, (_, count) in enumerate(data)
    ]
    # Horizontal control points keep the curve from dipping below zero.
    curve = f"M{points[0][0]:.1f} {points[0][1]:.1f}" + "".join(
        f"C{(a[0] + b[0]) / 2:.1f} {a[1]:.1f} {(a[0] + b[0]) / 2:.1f} {b[1]:.1f} {b[0]:.1f} {b[1]:.1f}"
        for a, b in zip(points, points[1:])
    )
    area = f"{curve}L{points[-1][0]:.1f} {bottom}L{left} {bottom}Z"
    total = sum(count for _, count in data)
    marks = ""
    for (x, y), (month, count) in zip(points, data):
        marks += f'<text x="{x:.1f}" y="{bottom + 30}" fill="#999" font-size="16" text-anchor="middle">{MONTHS[int(month[5:]) - 1]}</text>'
        marks += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#0a0a0a" stroke="#fff" stroke-width="3"/>'
        if count:
            marks += f'<text x="{x:.1f}" y="{y - 15:.1f}" fill="#fff" font-size="17" font-weight="700" text-anchor="middle">{count}</text>'
    label = f"{total} {noun} in the last 12 months"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{label}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">
<title>{label}</title>
<defs><pattern id="dots" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><circle cx="4" cy="4" r="1.7" fill="#fff"/></pattern>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity=".12"/></linearGradient>
<mask id="m"><rect y="{top}" width="{width}" height="{bottom - top}" fill="url(#fade)"/></mask></defs>
<rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="10" fill="#0a0a0a" stroke="#333" stroke-width="2"/>
<text x="{left - 20}" y="46" fill="#fff" font-size="19" font-weight="700">{label}</text>
<path d="M{left} {bottom}H{right}" stroke="#444" stroke-width="2"/>
<g mask="url(#m)"><path d="{area}" fill="url(#dots)"/></g>
<path d="{curve}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
{marks}
</svg>
"""


if __name__ == "__main__":
    OUT.write_text(draw(fetch(os.environ["PROFILE_LOGIN"], os.environ["GITHUB_TOKEN"])))
