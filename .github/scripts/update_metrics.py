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


# Cards are laid out in a single row on desktops and two rows on phones.
def card(values, columns):
    width, height = 364 * columns - 20, 184 * (4 // columns) - 20
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    .panel {{ fill:#f6f9fd; stroke:#d6e1ee }}
    .count {{ fill:#10223c }}
    .label {{ fill:#455b77 }}
    @media (prefers-color-scheme:dark) {{
      .panel {{ fill:#111c2d; stroke:#2c405b }}
      .count {{ fill:#f2f7ff }}
      .label {{ fill:#c2d1e5 }}
      .icon {{ stroke:currentColor }}
    }}
  </style>
  <g font-family="Arial, Helvetica, sans-serif">''']
    for i, (value, label, light, dark) in enumerate(values):
        row, col = divmod(i, columns)
        parts.append(f'''    <g transform="translate({col * 364} {row * 184})" color="{dark}">
      <rect x="1" y="1" width="342" height="162" rx="19" stroke-width="2" class="panel"/>
      <rect x="2" y="2" width="340" height="160" rx="18" fill="{dark}" opacity=".05"/>
      <rect x="27" y="48" width="68" height="68" rx="20" fill="{dark}" opacity=".17"/>
      <g class="icon" transform="translate(41 62) scale(1.66)" fill="none" stroke="{light}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICONS[i]}</g>
      <text class="count" x="118" y="83" font-size="57" font-weight="700" letter-spacing="-1.5">{value:,}</text>
      <text class="label" x="119" y="125" font-size="28">{label}</text>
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
        (len(titles), "Papers", "#007b76", "#23cdb2"),
        (citations, "Citations", "#145db7", "#439dff"),
        (len(repos), "Core repos", "#6744b5", "#ae89ff"),
        (total, "Total stars", "#995808", "#ffba44"),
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

<p align="center"><sub><a href="{link}">Papers, reports &amp; project stats ↗</a><br>Scholar&nbsp;({scholar_date.replace(" ", "&nbsp;")})&nbsp; · &nbsp;GitHub&nbsp;({today.replace(" ", "&nbsp;")})</sub></p>'''
    profile = replace_block(readme.read_text(encoding="utf-8"), "metrics", block)
    # Write only after the full set of sources has passed validation.
    for path, content in [(metrics, details), (readme, profile),
                          (Path("assets/metrics.svg"), card(values, 4)),
                          (Path("assets/metrics-mobile.svg"), card(values, 2))]:
        path.write_text(content, encoding="utf-8")
    print(alt)


if __name__ == "__main__":
    main()
