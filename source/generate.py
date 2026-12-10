# SPDX-License-Identifier: 0BSD
# Copyright (c) 2026 ohos-node
# This license applies to the generator code only; artwork are governed by ARTWORK-POLICY.md.

from html import escape
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
SVG_DIR = ASSETS / "svg"
PNG_DIR = ASSETS / "png"
PREVIEW_DIR = ROOT / "preview"
SIZES = (32, 400, 456, 512)

DARK = "#0D1626"
BLUE = "#4F8CFF"
CYAN = "#27B8C4"
GREEN = "#91E35B"
LIGHT_GREEN = "#B2F07B"

VARIANTS = [
    {
        "style": "logo-rounded",
        "name": "Logo Rounded",
        "description": "Dark rounded tile for organization avatars and brand display.",
        "background": True,
        "radius": 112,
    },
    {
        "style": "logo-square",
        "name": "Logo Square",
        "description": "Fully opaque dark square tile for organization avatars.",
        "background": True,
        "radius": 0,
    },
    {
        "style": "logo-transparent",
        "name": "Logo Transparent",
        "description": "Transparent artwork for brand display and websites.",
        "background": False,
        "radius": 0,
    },
]


def gradient_defs():
    return """
<linearGradient id="background" x1="70" y1="50" x2="442" y2="467" gradientUnits="userSpaceOnUse">
  <stop stop-color="#15233B"/>
  <stop offset="1" stop-color="#080E19"/>
</linearGradient>
<linearGradient id="wing" x1="65" y1="88" x2="232" y2="313" gradientUnits="userSpaceOnUse">
  <stop stop-color="#4F8CFF"/>
  <stop offset="1" stop-color="#3478F6"/>
</linearGradient>
<linearGradient id="body" x1="189" y1="190" x2="355" y2="320" gradientUnits="userSpaceOnUse">
  <stop stop-color="#53D6A0"/>
  <stop offset="1" stop-color="#91E35B"/>
</linearGradient>
"""


def bird():
    return """
<path d="M232 255 L84 72 L125 235 L38 220 L186 316 Z" fill="url(#wing)"/>
<path d="M194 290 L61 415 L165 275 L75 290 L180 235 Z" fill="#27B8C4"/>
<path d="M186 249 L302 188 L371 229 L319 302 L209 328 L162 299 Z" fill="url(#body)"/>
<path d="M302 188 L365 157 L409 186 L371 229 Z" fill="#91E35B"/>
<path d="M402 181 L484 151 L413 202 Z" fill="#B2F07B"/>
<path d="M270 235 L295 249 V279 L270 293 L245 279 V249 Z" fill="#10231D"/>
<circle cx="368" cy="187" r="9" fill="#10231D"/>
"""


def artwork(variant):
    background = ""
    if variant["background"]:
        background = f'<rect width="512" height="512" rx="{variant["radius"]}" fill="url(#background)"/>'
    return f"""
{background}
{bird()}
"""


def icon_svg(variant):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512" fill="none" role="img" aria-labelledby="title desc">
<title id="title">ohos-node — Node Wings {escape(variant['name'])}</title>
<desc id="desc">ohos-node Node Wings logo. {escape(variant['description'])}</desc>
<defs>{gradient_defs()}</defs>
{artwork(variant)}</svg>
"""


def preview_svg():
    width = 1800
    height = 720
    card_w = 536
    card_h = 440
    start_x = 68
    start_y = 190
    gap = 24
    symbols = []
    cards = []
    for index, variant in enumerate(VARIANTS):
        symbols.append(f'<symbol id="variant-{index + 1}" viewBox="0 0 512 512">{artwork(variant)}</symbol>')
        col = index % 3
        row = index // 3
        row_offset = (card_w + gap) // 2 if row else 0
        x = start_x + row_offset + col * (card_w + gap)
        y = start_y + row * (card_h + gap)
        transparent = not variant["background"]
        checker = ""
        circle_back = ""
        if transparent:
            checker = f'<rect x="{x + 24}" y="{y + 82}" width="240" height="240" rx="24" fill="url(#checker-light)"/>'
            circle_back = f'<circle cx="{x + 340}" cy="{y + 130}" r="44" fill="#F1F5F9"/>'
        palette = [DARK, BLUE, CYAN, GREEN, LIGHT_GREEN]
        dots = []
        for color_index, color in enumerate(palette):
            dots.append(f'<circle cx="{x + 30 + color_index * 25}" cy="{y + 402}" r="8" fill="{color}" stroke="#CBD5E1" stroke-width="1"/>')
        cards.append(f"""
<g>
  <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="24" fill="#FFFFFF"/>
  <text x="{x + 24}" y="{y + 42}" class="card-title">{index + 1:02d}  {escape(variant['name'].upper())}</text>
  {checker}
  <use xlink:href="#variant-{index + 1}" x="{x + 24}" y="{y + 82}" width="240" height="240"/>
  {circle_back}
  <clipPath id="logo-{index + 1}"><circle cx="{x + 340}" cy="{y + 130}" r="44"/></clipPath>
  <g clip-path="url(#logo-{index + 1})"><use xlink:href="#variant-{index + 1}" x="{x + 296}" y="{y + 86}" width="88" height="88"/></g>
  <text x="{x + 402}" y="{y + 126}" class="micro">88 PX</text>
  <text x="{x + 402}" y="{y + 145}" class="micro">CIRCLE</text>
  <rect x="{x + 296}" y="{y + 210}" width="64" height="64" rx="14" fill="#F1F5F9"/>
  <rect x="{x + 384}" y="{y + 210}" width="64" height="64" rx="14" fill="#172033"/>
  <use xlink:href="#variant-{index + 1}" x="{x + 312}" y="{y + 226}" width="32" height="32"/>
  <use xlink:href="#variant-{index + 1}" x="{x + 400}" y="{y + 226}" width="32" height="32"/>
  <text x="{x + 328}" y="{y + 293}" text-anchor="middle" class="micro">32 / LIGHT</text>
  <text x="{x + 416}" y="{y + 293}" text-anchor="middle" class="micro">32 / DARK</text>
  <text x="{x + 24}" y="{y + 360}" class="card-desc">{escape(variant['description'])}</text>
  <text x="{x + 24}" y="{y + 385}" class="file-name">ohos-node-{escape(variant['style'])}.svg</text>
  {''.join(dots)}
  <text x="{x + 166}" y="{y + 407}" class="palette-hex">#4F8CFF · #27B8C4 · #91E35B</text>
</g>
""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<defs>
  <pattern id="checker-light" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="#FFFFFF"/><path d="M0 0H12V12H0Z M12 12H24V24H12Z" fill="#E2E8F0"/></pattern>
  {gradient_defs()}
  {''.join(symbols)}
</defs>
<style>
  text {{ font-family: 'DejaVu Sans', sans-serif; }}
  .card-title {{ font-size: 20px; font-weight: 700; fill: #172033; letter-spacing: .3px; }}
  .card-desc {{ font-size: 12px; fill: #475569; }}
  .file-name {{ font-size: 11px; fill: #94A3B8; }}
  .palette-hex {{ font-size: 11px; fill: #64748B; }}
  .micro {{ font-size: 11px; font-weight: 700; fill: #94A3B8; letter-spacing: .4px; }}
</style>
<rect width="{width}" height="{height}" fill="#F2F5F9"/>
<rect x="68" y="52" width="10" height="78" rx="5" fill="#53D6A0"/>
<text x="100" y="89" font-size="38" font-weight="700" fill="#111C2E" letter-spacing=".8">OHOS-NODE</text>
<text x="100" y="124" font-size="17" font-weight="700" fill="#258B73" letter-spacing="1.2">LOGO REFERENCE</text>
<text x="720" y="121" font-size="17" font-weight="700" fill="#64748B">THREE BACKGROUNDS · SVG + PNG</text>
<text x="1732" y="78" text-anchor="end" font-size="13" font-weight="700" fill="#94A3B8" letter-spacing="1">CANVAS / 512 × 512</text>
<text x="1732" y="105" text-anchor="end" font-size="14" fill="#64748B">3 SVG variants · 12 PNG exports · Alpha preserved</text>
{''.join(cards)}
<text x="68" y="688" font-size="14" fill="#64748B">Each variant includes SVG, 32×32, 400×400, 456×456 and 512×512 PNG. Transparent versions retain an Alpha channel.</text>
<text x="1732" y="688" text-anchor="end" font-size="13" font-weight="700" fill="#94A3B8" letter-spacing=".5">ONE ARTWORK · THREE BACKGROUND VARIANTS</text>
</svg>
"""


def render(source, target, width, height):
    result = subprocess.run(
        [
            "inkscape",
            str(source),
            "--export-type=png",
            f"--export-filename={target}",
            f"--export-width={width}",
            f"--export-height={height}",
            "--export-area-page",
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    if result.stdout.strip():
        print(result.stdout.strip())


def main():
    for directory in [ASSETS, PREVIEW_DIR]:
        if directory.exists():
            shutil.rmtree(directory)
    SVG_DIR.mkdir(parents=True)
    PREVIEW_DIR.mkdir(parents=True)
    for size in SIZES:
        (PNG_DIR / str(size)).mkdir(parents=True)
    for variant in VARIANTS:
        stem = f"ohos-node-{variant['style']}"
        source = SVG_DIR / f"{stem}.svg"
        source.write_text("\n".join(line.rstrip() for line in icon_svg(variant).splitlines()) + "\n", encoding="utf-8")
        for size in SIZES:
            render(source, PNG_DIR / str(size) / f"{stem}-{size}.png", size, size)
        print(f"generated {stem}")
    preview = PREVIEW_DIR / "ohos-node-logo-reference.svg"
    preview.write_text("\n".join(line.rstrip() for line in preview_svg().splitlines()) + "\n", encoding="utf-8")
    render(preview, PREVIEW_DIR / "ohos-node-logo-reference.png", 1800, 720)
    print("generated ohos-node-logo-reference.svg and ohos-node-logo-reference.png")


if __name__ == "__main__":
    main()
