"""Gera os gráficos de atividade a partir dos dados públicos do GitHub.

O GitHub Actions roda este script todo dia. Se o GitHub mudar o formato da página,
ele para com erro e as últimas imagens boas continuam no perfil.
"""

import json
import os
import re
from collections import Counter
from datetime import date, timedelta
from urllib.request import Request, urlopen

from content import CONTENT
from svg import CYAN, DIM, EDGE, LANGS, MUTED, TEXT, W, card, save, text

USER = os.environ.get("GH_USER", "matheussouzav17")
LEVELS = ["#1A2130", "#1E3A8A", "#1D4ED8", "#3B82F6", "#7DD3FC"]
PALETTE = ["#3B82F6", "#38BDF8", "#1D4ED8", "#A5D8FF", "#6366F1", "#0EA5A4"]


def fetch(url):
    headers = {"User-Agent": "profile-stats"}
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GH_TOKEN']}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return response.read().decode()


def parse_calendar(html):
    """Devolve [(dia, contribuições, nível 0-4)] em ordem de data."""
    counts = {}
    for target, tip in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)', html):
        number = re.match(r"\s*([\d,]+) contribution", tip)
        counts[target] = int(number[1].replace(",", "")) if number else 0
    days = []
    for cell in re.findall(r"<td[^>]*\bdata-date=[^>]*>", html):
        attr = dict(re.findall(r'([\w-]+)="([^"]*)"', cell))
        days.append((date.fromisoformat(attr["data-date"]), counts[attr["id"]], int(attr["data-level"])))
    days.sort()
    if len(days) < 360 or any((n > 0) != (level > 0) for _, n, level in days):
        raise ValueError("O calendário de contribuições mudou de formato")
    return days


def longest_streak(days):
    best = run = 0
    for _, n, _ in days:
        run = run + 1 if n else 0
        best = max(best, run)
    return best


def language_shares(totals, limit=6):
    whole = sum(totals.values())
    return [(name, size / whole) for name, size in Counter(totals).most_common(limit)] if whole else []


def languages(repos):
    totals = Counter()
    for repo in repos:
        # Forks não são código próprio; as demos repetem o código do projeto original.
        if not repo["fork"] and not repo["name"].endswith("-demo"):
            totals.update(json.loads(fetch(repo["languages_url"])))
    return totals


def draw_stats(lang, c, days, repo_count):
    values = [sum(n for _, n, _ in days), sum(1 for _, n, _ in days if n), longest_streak(days), repo_count]
    body = card(W, 150)
    for i, (value, label) in enumerate(zip(values, c["stats"])):
        x = 110 + i * 220
        body += text(x, 66, value, 36, "url(#g)", 700, anchor="middle") + text(x, 92, label, 13.5, MUTED, anchor="middle")
        if i:
            body += f'<path d="M{i * 220} 34V96" {EDGE}/>'
    body += text(W / 2, 128, c["updated"].format(date.today().strftime(c["date"])), 11.5, DIM, cls="m", anchor="middle")
    save(lang, "stats", W, 150, ", ".join(f"{v} {l}" for v, l in zip(values, c["stats"])), body)


def label(value):
    return text(32, 40, "$", 13, CYAN, cls="m") + text(46, 40, value, 13, DIM, cls="m")


def draw_langs(lang, c, shares):
    rows = (len(shares) + 2) // 3
    h = 96 + rows * 28
    body, x, total = card(W, h) + label(c["langs"]), 32, sum(s for _, s in shares) or 1
    bar = ""
    for i, (name, share) in enumerate(shares):
        size = share / total * (W - 64)
        bar += f'<rect x="{x:.1f}" y="60" width="{max(size - 2, 1):.1f}" height="12" fill="{PALETTE[i]}"/>'
        x += size
        lx, ly = 32 + (i % 3) * 275, 104 + (i // 3) * 28
        body += f'<circle cx="{lx + 5}" cy="{ly - 5}" r="5" fill="{PALETTE[i]}"/>' + text(lx + 20, ly, name, 14)
        body += text(lx + 120, ly, f"{share:.1%}", 12.5, MUTED, cls="m")
    body += f'<g clip-path="url(#r)">{bar}</g>'
    save(lang, "langs", W, h, ", ".join(f"{n} {s:.1%}" for n, s in shares), body,
         defs=f'<clipPath id="r"><rect x="32" y="60" width="{W - 64}" height="12" rx="6"/></clipPath>')


def grid(days):
    """Acrescenta a semana (coluna) e o dia da semana (linha, domingo = 0)."""
    first = days[0][0] - timedelta(days=(days[0][0].weekday() + 1) % 7)
    for day, n, level in days:
        week, weekday = divmod((day - first).days, 7)
        yield day, n, level, week, weekday


def draw_heatmap(lang, c, days):
    body, step, last = card(W, 214) + label(c["heatmap"]), 15.3, -3
    for day, n, level, week, weekday in grid(days):
        x = 34 + week * step
        if day.day <= 7 and weekday == 0 and week - last >= 3:
            body += text(round(x, 1), 68, c["months"][day.month - 1], 11.5, MUTED, cls="m")
            last = week
        body += f'<rect x="{x:.1f}" y="{78 + weekday * step:.1f}" width="12.3" height="12.3" rx="3" fill="{LEVELS[level]}"/>'
    body += text(738, 201, c["less"], 11.5, MUTED, cls="m", anchor="end")
    for i, color in enumerate(LEVELS):
        body += f'<rect x="{745 + i * 14}" y="191" width="11" height="11" rx="3" fill="{color}"/>'
    body += text(820, 201, c["more"], 11.5, MUTED, cls="m")
    save(lang, "heatmap", W, 214, c["heatmap"], body)


def shade(color, factor):
    return "#" + "".join(f"{int(int(color[i:i + 2], 16) * factor):02x}" for i in (1, 3, 5))


def draw_heatmap_3d(lang, c, days):
    dx, dy, h = 13.4, 5.2, 440
    peak = max((n for _, n, _ in days), default=0) or 1
    body = card(W, h) + label(c["heatmap3d"])
    # Pinta de trás para a frente, para as barras próximas cobrirem as distantes.
    for _, n, level, week, weekday in sorted(grid(days), key=lambda d: d[3] + d[4]):
        x, y = 122 + (week - weekday) * dx, 100 + (week + weekday) * dy
        tall = 3 + (n / peak) ** 0.5 * 62 if n else 2
        a, b, top = dx * 0.9, dy * 0.9, y - tall
        color = LEVELS[level]
        body += (f'<path d="M{x - a:.1f} {top:.1f}L{x:.1f} {top + b:.1f}V{y + b:.1f}L{x - a:.1f} {y:.1f}Z" fill="{shade(color, .72)}"/>'
                 f'<path d="M{x + a:.1f} {top:.1f}L{x:.1f} {top + b:.1f}V{y + b:.1f}L{x + a:.1f} {y:.1f}Z" fill="{shade(color, .5)}"/>'
                 f'<path d="M{x:.1f} {top - b:.1f}L{x + a:.1f} {top:.1f}L{x:.1f} {top + b:.1f}L{x - a:.1f} {top:.1f}Z" fill="{color}"/>')
    save(lang, "heatmap-3d", W, h, c["heatmap3d"], body)


def main():
    days = parse_calendar(fetch(f"https://github.com/users/{USER}/contributions"))
    repos = json.loads(fetch(f"https://api.github.com/users/{USER}/repos?per_page=100"))
    shares = language_shares(languages(repos))
    for lang in LANGS:
        c = CONTENT[lang]
        draw_stats(lang, c, days, len(repos))
        draw_langs(lang, c, shares)
        draw_heatmap(lang, c, days)
        draw_heatmap_3d(lang, c, days)


if __name__ == "__main__":
    main()
