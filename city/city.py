"""Draws my last twelve months on GitHub as a city at night: a building is a month, a window is a day.

    GITHUB_TOKEN=... python3 city/city.py manalfarouq
    python3 city/city.py --days days.json     # [["2026-12-24", 3], ...], without the network

A window is lit when I contributed that day, warmer when I contributed more. The busier the month, the
taller the building. The sky, the desk and the letters are in scene.svg and scene-phone.svg.
"""
import json
import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
WALLS = ["#22103A", "#1B0B30", "#291445"]
DARK = "#3A2154"
LIGHTS = ["#A4503F", "#D98B3A", "#FFDF9E"]
LIGHTING_SECONDS = 2.8

# Where the city stands in each picture: left edge, ground, step between buildings, their width,
# step between windows, window width, lowest and highest building, letters used for the month.
VIEWS = {
    "scene.svg": ("city.svg", 372, 388, 39, 37, 5, 3, 84, 206, 3),
    "scene-phone.svg": ("city-phone.svg", 13, 330, 31.2, 29, 4, 2.6, 70, 168, 1),
}


def fetch(login: str) -> list[tuple[date, int]]:
    query = """query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar {
        weeks { contributionDays { date contributionCount } } } } } }"""
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": {"login": login}}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        answer = json.load(response)
    if answer.get("errors"):
        raise SystemExit(f"GitHub refused the question: {answer['errors']}")
    weeks = answer["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(date.fromisoformat(d["date"]), d["contributionCount"]) for week in weeks for d in week["contributionDays"]]


def by_month(days: list[tuple[date, int]]) -> list[list[tuple[date, int]]]:
    """The twelve most recent months. The oldest one of the calendar is often cut: it is left out."""
    months: dict[tuple[int, int], list[tuple[date, int]]] = {}
    for day, count in sorted(days):
        months.setdefault((day.year, day.month), []).append((day, count))
    return list(months.values())[-12:]


def light(count: int, busiest: int) -> str:
    """Three warmths, on a square root scale: one very busy day must not dim all the others."""
    return LIGHTS[min(2, int((count / busiest) ** 0.5 * 3))]


def number(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".")


def city(months, left, ground, step, width, pitch, pane, lowest, highest, letters) -> str:
    totals = [sum(count for _, count in month) for month in months]
    busiest_month = max(totals) or 1
    busiest_day = max(count for month in months for _, count in month) or 1
    first = months[0][0][0]
    span = (months[-1][-1][0] - first).days or 1
    margin = (width - 7 * pitch + (pitch - pane)) / 2
    out = []
    for i, month in enumerate(months):
        x = left + i * step
        height = round(lowest + (highest - lowest) * (totals[i] / busiest_month) ** 0.5)
        top = ground - height
        out.append(f'<path fill="{WALLS[i % 3]}" d="M{number(x)} {top}h{width}v{height}h-{width}Z"/>')
        offset = month[0][0].replace(day=1).weekday()
        floor = (height - 14) / 6
        dark = []
        for day, count in month:
            cell = offset + day.day - 1
            wx, wy = number(x + margin + cell % 7 * pitch), number(top + 8 + cell // 7 * floor)
            pane_height = number(floor * 0.6)
            if not count:
                dark.append(f"M{wx} {wy}h{pane}v{pane_height}h-{pane}Z")
                continue
            delay = (day - first).days / span * LIGHTING_SECONDS
            out.append(f'<path class="w" style="animation-delay:{delay:.2f}s" fill="{light(count, busiest_day)}" d="M{wx} {wy}h{pane}v{pane_height}h-{pane}Z"/>')
        # The unlit windows of the building, under the lit ones.
        out.append(f'<path fill="{DARK}" d="{"".join(dark)}"/>' if dark else "")
        label = MONTHS[month[0][0].month - 1]
        out.append(f'<use href="#{label}{letters}" x="{number(x + width / 2)}" y="{ground + 16}"/>')
    return "".join(out)


def main() -> None:
    if sys.argv[1] == "--days":
        days = [(date.fromisoformat(day), count) for day, count in json.loads(Path(sys.argv[2]).read_text())]
    else:
        days = fetch(sys.argv[1])
    months = by_month(days)
    for scene, (name, *place) in VIEWS.items():
        picture = (HERE / scene).read_text()
        assert picture.count("<!--city-->") == 1, scene
        (HERE.parent / "assets" / name).write_text(picture.replace("<!--city-->", city(months, *place)))
    lit = sum(1 for _, count in days if count)
    print(f"{len(months)} months, {lit} lit windows")


if __name__ == "__main__":
    main()
