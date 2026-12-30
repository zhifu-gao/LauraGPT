"""Run from the repo root with Python 3. Update Scholar and the paper list in METRICS.md by hand."""
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
import json
import os
import re

# Pin each public project by ID so a rename cannot silently change the count.
PROJECTS = {
    "modelscope/FunASR": 569959091,
    "QwenAudio/Fun-ASR": 1116516142,
    "QwenAudio/SenseVoice": 823429665,
    "QwenAudio/CosyVoice": 823430322,
    "modelscope/FunClip": 641795100,
    "ddlBoJack/emotion2vec": 723282884,
    "X-LANCE/SLAM-LLM": 708737761,
}

ICONS = (
    '<path d="M6 2h8l5 5v15H5V2z M14 2v6h5 M9 12h6 M9 16h5"/>',
    '<path d="M4 5h6v7c0 4-2 6-6 7v-3c2-1 3-2 3-4H4z M15 5h6v7c0 4-2 6-6 7v-3c2-1 3-2 3-4h-3z"/>',
    '<path d="M4 19V5a3 3 0 0 1 3-3h13v14H7a3 3 0 0 0 0 6h13v-6 M9 2v8l3-2 3 2V2"/>',
    '<path d="M12 2l3.1 6.5 7.1 1-5.1 5 1.2 7-6.3-3.3-6.3 3.3 1.2-7-5.1-5 7.1-1z"/>',
)


def fetch(name):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "LauraGPT-profile"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    req = Request("https://api.github.com/repos/" + name, headers=headers)
    with urlopen(req, timeout=20) as response:
        return json.load(response)


def read_stars():
    stars = {}
    for name, expected in PROJECTS.items():
        repo = fetch(name)
        value = repo["stargazers_count"]
        if (repo["id"] != expected or repo["fork"] or repo["private"]
                or type(value) is not int or value < 0 or repo["id"] in stars):
            raise ValueError(f"Unexpected repository data for {name}")
        stars[expected] = (repo["full_name"], value)
    return sorted(stars.values(), key=lambda pair: -pair[1])


def replace_block(source, key, body):
    start, end = f"<!-- {key}:start -->", f"<!-- {key}:end -->"
    if source.count(start) != 1 or source.count(end) != 1 or source.index(start) > source.index(end):
        raise ValueError(f"Check {key} markers")
    return source.split(start)[0] + f"{start}\n{body}\n{end}" + source.split(end)[1]


def card(values, columns):
    width, height = 280 * columns, 162 * (4 // columns)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <defs>
    <linearGradient id="bg" x2="1" y2=".35">
      <stop stop-color="#081828"/><stop offset=".52" stop-color="#10253e"/><stop offset="1" stop-color="#1b1d41"/>
    </linearGradient>
  </defs>
  <rect width="100%" height="100%" rx="16" fill="url(#bg)"/>
  <g font-family="Arial, Helvetica, sans-serif" text-anchor="middle">''']
    for i, (value, label, color, icon_x) in enumerate(values):
        y, x = divmod(i, columns)
        parts.append(f'''    <g transform="translate({x * 280} {y * 162})">''')
        if x:
            parts.append('      <path d="M0 32v98" stroke="#a5c4ef" stroke-opacity=".24"/>')
        if y:
            parts.append('      <path d="M26 0h228" stroke="#a5c4ef" stroke-opacity=".24"/>')
        parts.append(f'''      <text x="140" y="81" font-size="57" font-weight="700" fill="#f5faff">{value:,}</text>
      <g transform="translate({icon_x} 103)" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</g>
      <text x="158" y="125" font-size="28" fill="#d6e4f6">{label}</text>
    </g>''')
    return "\n".join(parts) + "\n  </g>\n</svg>\n"


def main():
    metrics, readme = Path("METRICS.md"), Path("README.md")
    source = metrics.read_text(encoding="utf-8")
    titles = re.findall(r"^- \d{4} · \[([^\]]+)\]\(", source, re.M)
    if not titles or len(titles) != len(set(t.casefold() for t in titles)):
        raise ValueError("Missing titles or duplicate papers in METRICS.md")
    scholar_date = re.search(r"Google Scholar\]\(.+?\) · (\d+ \w+ \d{4})", source)[1]
    citations, _h_index, _i10_index = (int(v.replace(",", "")) for v in re.search(
        r"^\| ([\d,]+) \| (\d+) \| (\d+) \|$", source, re.M).groups())
    repos = read_stars()
    total = sum(count for _, count in repos)
    today = datetime.now(timezone.utc).strftime("%d %b %Y").lstrip("0")
    table = [f"GitHub · {today}", "", "| Repository | Stars |", "| --- | ---: |"]
    table += [f"| [{name}](https://github.com/{name}) | {count:,} |" for name, count in repos]
    table.append(f"| **{len(repos)} repositories** | **{total:,}** |")
    details = replace_block(source, "repos", "\n".join(table))
    values = [
        (len(titles), "Papers", "#55e2d3", 67),
        (citations, "Citations", "#75c9ff", 55),
        (len(repos), "Core repos", "#aeaaff", 39),
        (total, "Total stars", "#ffce7d", 44),
    ]
    alt = (f"{len(titles)} papers including preprints and reports, {citations:,} Google Scholar "
           f"citations, {len(repos)} core repositories, {total:,} GitHub stars")
    link = "https://github.com/LauraGPT/LauraGPT/blob/main/METRICS.md"
    block = f'''<a href="{link}">
  <picture>
    <source media="(max-width: 600px)" srcset="./assets/metrics-mobile.svg">
    <img src="./assets/metrics.svg" width="100%" alt="{alt}">
  </picture>
</a>

<sub><a href="{link}">Papers, reports &amp; project stats ↗</a> &nbsp; · &nbsp; Scholar ({scholar_date}) &nbsp; · &nbsp; GitHub ({today})</sub>'''
    profile = replace_block(readme.read_text(encoding="utf-8"), "metrics", block)
    # Write only after the full set of sources has passed validation.
    for path, content in [(metrics, details), (readme, profile),
                          (Path("assets/metrics.svg"), card(values, 4)),
                          (Path("assets/metrics-mobile.svg"), card(values, 2))]:
        path.write_text(content, encoding="utf-8")
    print(alt)


if __name__ == "__main__":
    main()
