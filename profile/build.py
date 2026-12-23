"""Gera as imagens fixas: banner, títulos, cards e rodapé."""

from content import CONTENT, PROJECT_STACK
from svg import (BG, BLUE, CARD, CHIP, CYAN, DIM, EDGE, LANGS, LIGHT, MUTED, TEXT, W,
                 card, paragraph, save, text, width)

NAME = "Matheus Souza"

MONOGRAM = """<g fill="none" stroke-width="17" stroke-linejoin="round" stroke-linecap="round">
<path d="M0 100V0L36 48L72 0V100" stroke="#F1F5F9"/>
<path d="M156 0H122A25 25 0 0 0 122 50H134A25 25 0 0 1 134 100H98" stroke="url(#g)"/></g>"""

ICONS = {
    "web": '<rect x="1" y="3" width="22" height="18" rx="3"/><path d="M1 9H23M5 6H5.1M8 6H8.1"/>',
    "api": '<path d="M7 5L1 12L7 19M17 5L23 12L17 19M14 3L10 21"/>',
    "data": '<path d="M2 2V22H23M7 18V12M12 18V6M17 18V9"/>',
    "ai": '<path d="M11 3L13.5 9.5L20 12L13.5 14.5L11 21L8.5 14.5L2 12L8.5 9.5ZM20 2V7M17.5 4.5H22.5"/>',
}

MOTION = """
.a { animation: a 14s ease-in-out infinite alternate; } .b { animation: b 18s ease-in-out infinite alternate; }
@keyframes a { to { transform: translate(80px, 30px); } } @keyframes b { to { transform: translate(-100px, -20px); } }
.in { animation: in .8s ease-out both; } @keyframes in { from { opacity: 0; transform: translateY(8px); } }
"""


def glow(h):
    defs = (f'<clipPath id="c"><rect width="{W}" height="{h}" rx="18"/></clipPath>'
            '<filter id="f" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="46"/></filter>'
            '<pattern id="p" width="28" height="28" patternUnits="userSpaceOnUse">'
            '<path d="M28 0H0V28" fill="none" stroke="#D7E2EA" stroke-opacity=".05"/></pattern>')
    body = (f'<g clip-path="url(#c)"><rect width="{W}" height="{h}" fill="{BG}"/>'
            f'<rect width="{W}" height="{h}" fill="url(#p)"/><g filter="url(#f)">'
            f'<circle class="a" cx="660" cy="20" r="105" fill="{BLUE}" opacity=".6"/>'
            f'<circle class="b" cx="840" cy="{h - 20}" r="95" fill="{CYAN}" opacity=".26"/></g></g>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{h - 1}" rx="18" fill="none" {EDGE}/>')
    return defs, body


def header(lang, c):
    defs, body = glow(250)
    body += f'<g transform="translate(60 75)">{MONOGRAM}</g><g class="in">'
    body += text(268, 98, NAME, 46, "#F1F5F9", 700) + text(268, 132, c["role"], 21, "url(#g)", 600)
    body += '<rect x="268" y="148" width="120" height="3" rx="1.5" fill="url(#g)"/>'
    body += text(268, 180, c["tagline"], 15.5, TEXT) + text(268, 207, "~ " + c["place"], 13, MUTED, cls="m") + "</g>"
    save(lang, "header", W, 250, f"{NAME}. {c['role']}. {c['tagline']}.", body, MOTION, defs)


def titles(lang, c):
    for n, (key, label) in enumerate(c["titles"].items(), 1):
        x = 62 + width(label, 21) + 34
        body = text(2, 27, f"{n:02} /", 14, LIGHT, cls="m") + text(62, 28, label, 21, TEXT, 600)
        body += f'<path d="M{x} 21H{W}" {EDGE}/><rect x="{x}" y="20" width="64" height="2" fill="url(#g)"/>'
        # Fundo próprio: o título também precisa ser legível no tema claro do GitHub.
        save(lang, f"title-{key}", W + 28, 48, label,
             f'<rect width="{W + 28}" height="48" rx="10" fill="#0D1117"/><g transform="translate(14 3)">{body}</g>')


def about(lang, c):
    body = card(W, 236) + text(32, 42, "$", 13, CYAN, cls="m") + text(46, 42, c["about_label"], 13, DIM, cls="m")
    body += paragraph(32, 74, c["about"], 15.5, 530, 25, TEXT)
    body += f'<path d="M572 32V204" {EDGE}/>'
    body += text(600, 42, "$", 13, CYAN, cls="m") + text(614, 42, c["points_label"], 13, DIM, cls="m")
    for i, point in enumerate(c["points"]):
        y = 82 + i * 38
        body += (f'<circle cx="609" cy="{y - 5}" r="9" fill="{BLUE}" fill-opacity=".3" stroke="{LIGHT}"/>'
                 f'<path d="M605 {y - 5}L608 {y - 2}L613.5 {y - 8}" fill="none" stroke="{CYAN}" stroke-width="1.8"/>')
        body += text(628, y, point, 14.5)
    save(lang, "about", W, 236, c["about"], body)


def services(lang, c):
    body = card(W, 220) + f'<path d="M440 28V192M32 110H848" {EDGE}/>'
    for i, (icon, name, desc) in enumerate(c["services"]):
        x, y = 32 + (i % 2) * 432, 36 + (i // 2) * 98
        body += (f'<rect x="{x}" y="{y}" width="50" height="50" rx="12" fill="{BLUE}" fill-opacity=".2" stroke="{LIGHT}" stroke-opacity=".35"/>'
                 f'<g transform="translate({x + 13} {y + 13})" fill="none" stroke="{CYAN}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
        body += text(x + 68, y + 15, name, 17, TEXT, 600) + paragraph(x + 68, y + 37, desc, 13.5, 305, 19)
    save(lang, "services", W, 220, "; ".join(s[1] for s in c["services"]), body)


def projects(lang, c):
    w, h = 432, 226
    for key, (tag, name, badge, desc) in c["projects"].items():
        bw = len(badge) * 7 + 32
        body = card(w, h) + f'<path d="M14 1.5H{w - 14}" stroke="url(#g)" stroke-width="3"/>'
        body += text(26, 41, tag, 11.5, CYAN, cls="m")
        body += f'<rect x="{w - 22 - bw}" y="24" width="{bw}" height="25" rx="12.5" fill="{BLUE}" fill-opacity=".25" stroke="{LIGHT}" stroke-opacity=".5"/>'
        body += f'<circle cx="{w - 8 - bw}" cy="36.5" r="3.5" fill="{CYAN}"/>' + text(w - bw, 40.5, badge, 11, TEXT, 700, "m")
        body += text(26, 78, name, 23, "#F1F5F9", 700) + paragraph(26, 106, desc, 14, 375, 21)
        x = 26
        for tech in PROJECT_STACK[key]:
            tw = len(tech) * 6.8 + 20
            body += f'<rect x="{x}" y="180" width="{tw}" height="25" rx="12.5" fill="{CHIP}" {EDGE}/>'
            body += text(x + tw / 2, 196.5, tech, 11.5, TEXT, cls="m", anchor="middle")
            x += tw + 7
        save(lang, f"project-{key}", w, h, f"{name}: {desc}", body)


def footer(lang, c):
    defs, body = glow(110)
    body += f'<g transform="translate(40 36) scale(.38)">{MONOGRAM}</g>'
    body += text(124, 53, c["thanks"], 19, "#F1F5F9", 600) + text(124, 76, "github.com/matheussouzav17", 13, MUTED, cls="m")
    save(lang, "footer", W, 110, c["thanks"], body, MOTION, defs)


if __name__ == "__main__":
    for lang in LANGS:
        for piece in (header, titles, about, services, projects, footer):
            piece(lang, CONTENT[lang])
