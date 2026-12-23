"""Cores e peças comuns a todas as imagens do perfil."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGS = ("pt", "en")
W = 880

BG, CARD, CHIP = "#0B0D12", "#10141C", "#151C2A"
TEXT, MUTED, DIM = "#DCE6EE", "#93A1B2", "#728093"
BLUE, LIGHT, CYAN = "#1D4ED8", "#3B82F6", "#38BDF8"
EDGE = 'stroke="#D7E2EA" stroke-opacity="0.14"'

STYLE = """
text { font-family: 'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif; }
.m { font-family: 'Cascadia Code', Consolas, 'SFMono-Regular', Menlo, monospace; }
"""
DEFS = f"""<linearGradient id="g"><stop stop-color="{LIGHT}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>"""


def text(x, y, value, size=14, fill=TEXT, weight=400, cls="", anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'class="{cls}" text-anchor="{anchor}">{escape(str(value))}</text>')


def width(value, size):
    """Largura aproximada em fonte sem serifa (o SVG não consegue medir texto)."""
    units = sum(0.85 if c in "MWmw" else 0.29 if c in "il.,:;'|!I ()" else 0.56 for c in value)
    return units * size


def paragraph(x, y, value, size, max_width, leading, fill=MUTED):
    lines = [""]
    for word in value.split():
        trial = f"{lines[-1]} {word}".strip()
        if width(trial, size) > max_width and lines[-1]:
            lines.append(word)
        else:
            lines[-1] = trial
    return "".join(text(x, y + i * leading, line, size, fill) for i, line in enumerate(lines))


def card(w, h):
    return f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="14" fill="{CARD}" {EDGE}/>'


def save(lang, name, w, h, title, body, style="", defs=""):
    folder = ROOT / lang
    folder.mkdir(exist_ok=True)
    (folder / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(title)}">\n<style>{STYLE}{style}'
        "@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }</style>\n"
        f"<defs>{DEFS}{defs}</defs>\n{body}\n</svg>\n", encoding="utf-8", newline="\n")
