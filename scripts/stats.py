"""Build the profile dashboard from public GitHub REST data."""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import json
from urllib.request import Request, urlopen

from PIL import Image, ImageDraw, ImageFont

OWNER = "VEXOREN"
OUTPUT = Path(__file__).resolve().parents[1] / "stats.gif"
UPDATE = "Refresh profile statistics"


def get(path: str) -> list | dict:
    request = Request("https://api.github.com/" + path, headers={"User-Agent": "VEXOREN-profile"})
    with urlopen(request, timeout=30) as response:
        return json.load(response)


def pages(path: str):
    separator = "&" if "?" in path else "?"
    page = 1
    while True:
        items = get(f"{path}{separator}per_page=100&page={page}")
        yield from items
        if len(items) < 100:
            return
        page += 1


def collect() -> tuple[int, Counter, Counter]:
    languages, commits = Counter(), Counter()
    count = 0
    for repo in pages(f"users/{OWNER}/repos?type=owner"):
        if repo["fork"] or repo["private"]:
            continue
        count += 1
        if not repo["size"] and not repo["pushed_at"]:
            continue
        path = "repos/" + repo["full_name"]
        languages.update(get(path + "/languages"))
        if not repo["size"]:
            continue
        for record in pages(f"{path}/commits?author={OWNER}"):
            commit = record["commit"]
            if repo["name"].upper() == OWNER and commit["message"].split("\n")[0] == UPDATE:
                continue
            commits[commit["author"]["date"][:7]] += 1
    return count, commits, languages


def months(now: datetime) -> list[str]:
    result = []
    for offset in range(11, -1, -1):
        year, month = divmod(now.year * 12 + now.month - 1 - offset, 12)
        result.append(f"{year}-{month + 1:02}")
    return result


BG, LINE, MUTED, WHITE = "#060f19", "#183342", "#86abb8", "#e0fff8"
MINT, CYAN = "#45f9b2", "#38d8de"
COLORS = [MINT, CYAN, "#6eaffc", "#bf9bff", "#ff947b"]
FONT = ImageFont.load_default_imagefont()


def render(repos: int, commits: Counter, languages: Counter, now: datetime) -> list[Image.Image]:
    base = Image.new("RGB", (480, 144), BG)
    draw = ImageDraw.Draw(base)

    def label(x: int, y: int, value: str, color: str = WHITE) -> None:
        draw.text((x, y), value, fill=color, font=FONT)

    draw.rectangle((0, 0, 479, 21), fill="#102535")
    label(10, 5, "vexoren@github", MINT)
    label(96, 5, "$ stats --public")
    for i, color in enumerate([MINT, CYAN, "#ff627a"]):
        draw.rectangle((444+i*9, 9, 447+i*9, 12), color)
    draw.line((234, 30, 234, 134), LINE)
    for i, (name, value) in enumerate([("REPOS", repos), ("COMMITS", sum(commits.values())),
                                        ("LANGUAGES", len(languages))]):
        x = 12 + i*73
        label(x, 27, name, MUTED)
        label(x, 40, str(value), MINT)
        if i < 2:
            draw.line((x+60, 30, x+60, 50), LINE)
    dates = months(now)
    values = [commits[date] for date in dates]
    label(12, 61, "COMMITS / MONTH", WHITE)
    label(164, 61, "12 MONTHS", MUTED)
    for y in [79, 99, 119]:
        draw.line((12, y, 218, y), LINE)
    label(12, 123, dates[0], MUTED)
    label(177, 123, dates[-1], MUTED)
    label(249, 27, "LANGUAGES BY SIZE")
    top = languages.most_common(5)
    if len(languages) > 5:
        top[4] = ("Other", sum(v for _, v in languages.most_common()[4:]))
    for i, (language, size) in enumerate(top):
        y = 48 + 18*i
        share = size / sum(languages.values())
        label(249, y-3, language[:14])
        label(431, y-3, f"{share:5.1%}", COLORS[i])
        draw.rectangle((339, y, 421, y+4), LINE)
        draw.rectangle((339, y, 339+round(82*share), y+4), COLORS[i])

    frames = []
    for tick in range(12):
        frame = base.copy()
        draw = ImageDraw.Draw(frame)
        if tick % 4 < 2:
            draw.rectangle((195, 8, 199, 15), MINT)
        for i, value in enumerate(values):
            x = 14+i*17
            height = round(value*40/max(1, max(values))) if value else 0
            active = tick == i
            if active:
                draw.rectangle((x, 76, x+12, 119), "#12313a")
            if height:
                draw.rectangle((x, 120-height, x+12, 119), MINT if active else "#118874")
                draw.line((x, 120-height, x+12, 120-height), WHITE if active else MINT)
            else:
                draw.line((x, 119, x+12, 119), "#325767")
        frames.append(frame.resize((960, 288), Image.Resampling.NEAREST))
    return frames


if __name__ == "__main__":
    data = collect()
    print("Public repositories, monthly commits and language bytes:", data)
    frames = render(*data, datetime.now(timezone.utc))
    frames[0].save(OUTPUT, save_all=True, append_images=frames[1:], loop=0, duration=300)
