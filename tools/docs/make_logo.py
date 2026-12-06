"""Generates the H7ModEngine logo: logo.svg (the emblem) and logo-wordmark.svg (emblem + name).
Usage: python tools/docs/make_logo.py docs/assets"""
import math, os, sys

out = sys.argv[1]
AMBER, AMBER_DARK, GOLD = '#FFB300', '#C77800', '#FFE082'


def gear(cx, cy, r_out, r_root, teeth, top=0.38, base=0.56):
    """Gear outline: each tooth is a trapezoid, `base`/`top` = share of the pitch at root/tip."""
    pts = []; step = 2 * math.pi / teeth
    for i in range(teeth):
        a = i * step - math.pi / 2
        for ang, r in ((a - step * base / 2, r_root), (a - step * top / 2, r_out),
                       (a + step * top / 2, r_out), (a + step * base / 2, r_root)):
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return 'M' + ' L'.join('%.2f %.2f' % p for p in pts) + ' Z'


def mark(prefix):
    """The emblem on a 256x256 canvas; prefix keeps ids unique when the mark is embedded twice."""
    p = prefix
    return f'''
  <defs>
    <linearGradient id="{p}shield" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#7E57C2"/>
      <stop offset="1" stop-color="#311B92"/>
    </linearGradient>
    <linearGradient id="{p}gear" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{GOLD}"/>
      <stop offset="0.5" stop-color="{AMBER}"/>
      <stop offset="1" stop-color="{AMBER_DARK}"/>
    </linearGradient>
    <mask id="{p}moon">
      <rect width="256" height="256" fill="#fff"/>
      <circle cx="142" cy="112" r="31" fill="#000"/>
    </mask>
  </defs>
  <path d="{gear(128, 128, 122, 104, 12)}" fill="url(#{p}gear)"/>
  <circle cx="128" cy="128" r="90" fill="#1A0B3D"/>
  <path d="M128 50 L184 68 L184 132 C184 166 161 190 128 207 C95 190 72 166 72 132 L72 68 Z"
        fill="url(#{p}shield)" stroke="{AMBER}" stroke-width="6" stroke-linejoin="round"/>
  <circle cx="124" cy="126" r="38" fill="{GOLD}" mask="url(#{p}moon)"/>
  <circle cx="164" cy="82" r="8" fill="{AMBER}"/>
  <circle cx="164" cy="82" r="20" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="4 5" opacity="0.8"/>'''


logo = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256" role="img" aria-label="H7ModEngine">
  <title>H7ModEngine</title>{mark('m-')}
</svg>
'''

wordmark = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 256" width="960" height="256" role="img" aria-label="H7ModEngine">
  <title>H7ModEngine</title>
  <style>
    /* mid-tone colours readable on light and dark pages alike (GitHub's theme need not match the OS one) */
    .name {{ font: 700 96px Georgia, "Times New Roman", serif; fill: #7E57C2; }}
    .h7 {{ fill: {AMBER_DARK}; }}
    .tag {{ font: 600 28px "Segoe UI", Helvetica, Arial, sans-serif; fill: #9575CD; letter-spacing: 3px; }}
  </style>
  <g>{mark('w-')}
  </g>
  <text x="280" y="138" class="name" textLength="650" lengthAdjust="spacingAndGlyphs"><tspan class="h7">H7</tspan>ModEngine</text>
  <text x="284" y="188" class="tag" textLength="520" lengthAdjust="spacing">LUA MODDING FOR HEROES VII</text>
</svg>
'''

os.makedirs(out, exist_ok=True)
open(os.path.join(out, 'logo.svg'), 'w', encoding='utf-8', newline='\n').write(logo)
open(os.path.join(out, 'logo-wordmark.svg'), 'w', encoding='utf-8', newline='\n').write(wordmark)
print('written to', out)
