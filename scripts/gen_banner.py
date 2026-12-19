"""Gera assets/banner-light.svg e banner-dark.svg no estilo Cream & Ink do taskletto.app.

Uso: python3 scripts/gen_banner.py assets

As fontes (Bricolage Grotesque 800 e Inter 500/700) vão embutidas em base64,
recortadas pelo Google Fonts só com os caracteres usados no banner.
"""
import base64
import subprocess
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
FONTS = Path(__file__).parent / ".fonts-cache"
FONTS.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"

# ---- textos ----------------------------------------------------------------
KICKER = "★ Olá, eu sou o"
NAME_A, NAME_B = "Lucas", "Bonavina"
SUB_A, SUB_B, SUB_C = "Full-Stack Developer & AI Engineer. Criador do ", "Taskletto", "."
CTA = "taskletto.app →"
CHIPS = ["São Paulo, BR", "8+ anos de código", "Python · PHP · TypeScript"]
STICKER = ["supervisionado", "por 3 gatos"]

DISPLAY_TXT = NAME_A + " " + NAME_B
INTER500_TXT = SUB_A + SUB_C + "".join(CHIPS)
INTER700_TXT = KICKER + SUB_B + CTA + "".join(STICKER)


def font(family: str, text: str, name: str) -> str:
    path = FONTS / f"{name}.woff2"
    chars = "".join(sorted(set(text)))
    stamp = FONTS / f"{name}.chars"
    if not path.exists() or not stamp.exists() or stamp.read_text() != chars:
        css = subprocess.run(
            ["curl", "-s", "-A", UA, "--get", "https://fonts.googleapis.com/css2",
             "--data-urlencode", f"family={family}", "--data-urlencode", f"text={chars}"],
            capture_output=True, text=True, check=True).stdout
        url = css.split("url(")[1].split(")")[0]
        subprocess.run(["curl", "-s", url, "-o", str(path)], check=True)
        stamp.write_text(chars)
    return base64.b64encode(path.read_bytes()).decode()


F_DISPLAY = font("Bricolage Grotesque:opsz,wght@96,800", DISPLAY_TXT, "display")
F_I500 = font("Inter:wght@500", INTER500_TXT, "inter500")
F_I700 = font("Inter:wght@700", INTER700_TXT, "inter700")

W, H = 1280, 380


def banner(dark: bool) -> str:
    if dark:
        bg, ink_txt, body = "#2D1405", "#FBF6EE", "rgba(251,246,238,.8)"
        dot = "rgba(251,246,238,.07)"
        kicker_fill, kicker_stroke, kicker_txt = "#FF8D48", "#FF8D48", "#2D1405"
        accent = "#FF8D48"
        cta_bg, cta_txt, cta_shadow = "#FF8D48", "#2D1405", "#C2531B"
        chip_stroke, chip_txt = "rgba(251,246,238,.18)", "rgba(251,246,238,.85)"
        sticker_bg, sticker_txt, sticker_stroke = "#FBF6EE", "#2D1405", "#FBF6EE"
        glow = '<ellipse cx="1040" cy="170" rx="300" ry="210" fill="#EA6E29" opacity=".28" filter="url(#blur)" class="breathe"/>'
        rays = "#FF8D48"
    else:
        bg, ink_txt, body = "#FBF6EE", "#2D1405", "rgba(45,20,5,.72)"
        dot = "rgba(45,20,5,.07)"
        kicker_fill, kicker_stroke, kicker_txt = "#FFFFFF", "#2D1405", "#2D1405"
        accent = "#FF8D48"
        cta_bg, cta_txt, cta_shadow = "#2D1405", "#FBF6EE", "#FF8D48"
        chip_stroke, chip_txt = "rgba(45,20,5,.14)", "rgba(45,20,5,.78)"
        sticker_bg, sticker_txt, sticker_stroke = "#FF8D48", "#2D1405", "#2D1405"
        glow = ('<path d="M960 40 C1080 10 1220 70 1230 170 C1240 280 1120 340 1010 310 C900 285 850 200 880 120 C895 80 920 50 960 40Z" '
                'fill="#FFAD7A" opacity=".45" filter="url(#blur)" class="breathe"/>')
        rays = "#EA6E29"

    # chips com largura aproximada pelo nº de caracteres (Inter 500, 15px ≈ 8.3px/char)
    chips, x = [], 330
    for c in CHIPS:
        w = round(len(c) * 8.3 + 34)
        chips.append(
            f'<rect x="{x}" y="296" width="{w}" height="40" rx="20" fill="none" stroke="{chip_stroke}" stroke-width="2"/>'
            f'<text x="{x + w / 2}" y="321" class="i5" font-size="15" text-anchor="middle" fill="{chip_txt}">{c.replace("&", "&amp;")}</text>')
        x += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Lucas Bonavina: Full-Stack Developer e AI Engineer, criador do Taskletto">
  <defs>
    <style>
      @font-face {{ font-family: 'BG'; font-weight: 800; src: url(data:font/woff2;base64,{F_DISPLAY}) format('woff2'); }}
      @font-face {{ font-family: 'IN'; font-weight: 500; src: url(data:font/woff2;base64,{F_I500}) format('woff2'); }}
      @font-face {{ font-family: 'IN'; font-weight: 700; src: url(data:font/woff2;base64,{F_I700}) format('woff2'); }}
      .d {{ font-family: 'BG', 'Segoe UI', Helvetica, Arial, sans-serif; font-weight: 800; }}
      .i5 {{ font-family: 'IN', 'Segoe UI', Helvetica, Arial, sans-serif; font-weight: 500; }}
      .i7 {{ font-family: 'IN', 'Segoe UI', Helvetica, Arial, sans-serif; font-weight: 700; }}
      .ray {{ animation: ray 3.2s ease-in-out infinite; }}
      .ray:nth-child(2) {{ animation-delay: .15s }} .ray:nth-child(3) {{ animation-delay: .3s }}
      .ray:nth-child(4) {{ animation-delay: .45s }} .ray:nth-child(5) {{ animation-delay: .6s }}
      @keyframes ray {{ 0%,100% {{ opacity: .55 }} 45% {{ opacity: 1 }} }}
      .float {{ animation: float 6s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
      @keyframes float {{ 0%,100% {{ transform: translateY(0) rotate(6deg) }} 50% {{ transform: translateY(-8px) rotate(6deg) }} }}
      .breathe {{ animation: breathe 7s ease-in-out infinite; }}
      @keyframes breathe {{ 0%,100% {{ opacity: .3 }} 50% {{ opacity: .5 }} }}
      @media (prefers-reduced-motion: reduce) {{
        .ray, .float, .breathe {{ animation: none; }}
        .float {{ transform: rotate(6deg); }}
      }}
    </style>
    <pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="14" cy="14" r="1.6" fill="{dot}"/></pattern>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
    <filter id="shadow"><feDropShadow dx="5" dy="5" stdDeviation="0" flood-color="{cta_shadow}"/></filter>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>
  </defs>

  <g clip-path="url(#card)">
    <rect width="{W}" height="{H}" fill="{bg}"/>
    <rect width="{W}" height="{H}" fill="url(#dots)"/>
    {glow}

    <!-- meio sol do Taskletto -->
    <g transform="translate(1000 175)" stroke="{rays}" stroke-width="24" stroke-linecap="round" fill="none">
      <line class="ray" x1="0" y1="-62" x2="0" y2="-124"/>
      <line class="ray" x1="43.8" y1="-43.8" x2="87.7" y2="-87.7"/>
      <line class="ray" x1="62" y1="0" x2="124" y2="0"/>
      <line class="ray" x1="43.8" y1="43.8" x2="87.7" y2="87.7"/>
      <line class="ray" x1="0" y1="62" x2="0" y2="124"/>
    </g>

    <!-- adesivo: supervisionado por 3 gatos -->
    <g class="float">
      <g transform="translate(1062 258)">
        <rect x="0" y="0" width="176" height="62" rx="16" fill="{sticker_bg}" stroke="{sticker_stroke}" stroke-width="2.5"/>
        <text x="88" y="27" class="i7" font-size="15" text-anchor="middle" fill="{sticker_txt}">{STICKER[0]}</text>
        <text x="88" y="47" class="i7" font-size="15" text-anchor="middle" fill="{sticker_txt}">{STICKER[1]}</text>
      </g>
    </g>

    <!-- kicker (StickerBadge) -->
    <g class="rv"><g transform="translate(72 58) rotate(-3)">
      <rect x="0" y="0" width="172" height="40" rx="20" fill="{kicker_fill}" stroke="{kicker_stroke}" stroke-width="2"/>
      <text x="86" y="26" class="i7" font-size="16" text-anchor="middle" fill="{kicker_txt}">{KICKER}</text>
    </g></g>

    <!-- nome -->
    <text class="d rv rv1" x="66" y="190" font-size="92" letter-spacing="-3" fill="{ink_txt}">{NAME_A} {NAME_B}</text>
    <path class="scribble" d="M{SCRIB_X0} 214 Q {(SCRIB_X0 + SCRIB_X1) / 2} 200 {SCRIB_X1} 209 Q {SCRIB_X1 - 40} 213 {SCRIB_X1 - 70} 216 Q {(SCRIB_X0 + SCRIB_X1) / 2} 216 {SCRIB_X0 + 30} 225"
          fill="none" stroke="{accent}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>

    <!-- subtítulo -->
    <text class="i5 rv rv2" x="72" y="258" font-size="25" fill="{body}">{SUB_A.replace("&", "&amp;")}<tspan class="i7" fill="{ink_txt}">{SUB_B}</tspan>{SUB_C}</text>

    <!-- CTA (PillButton com sombra dura) + chips -->
    <g class="rv rv3">
      <g filter="url(#shadow)"><rect x="72" y="294" width="240" height="44" rx="22" fill="{cta_bg}"/></g>
      <text x="192" y="322" class="i7" font-size="17" text-anchor="middle" fill="{cta_txt}">{CTA}</text>
      {"".join(chips)}
    </g>
  </g>
</svg>
'''


SCRIB_X0, SCRIB_X1 = 318, 655
for dark, name in [(False, "banner-light.svg"), (True, "banner-dark.svg")]:
    (OUT / name).write_text(banner(dark), encoding="utf-8")
print("ok", [(OUT / n).stat().st_size for n in ("banner-light.svg", "banner-dark.svg")])
