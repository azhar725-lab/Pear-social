"""Pear Consultancy carousel builder, v2 (Dec 2026 restyle).
Usage: python3 tools/make_post_v2.py spec.json OUTDIR      then: (cd tools && node shot.js ../OUTDIR N)

spec.json = {
 "series": "EHO FILES",                       short tag shown on every slide
 "cover": {"image": "assets/covers/kitchen-night.jpg",   path relative to the repo root
           "title": "Would your kitchen pass an <A>EHO visit</A> today?",   5-9 words, accent in <A>
           "sub": "Three things they check in the first ten minutes."},     one short line
 "tone": optional "navy" | "olive" | "rust" (otherwise set by series: Launch Ready olive, Real Results rust, the rest navy)
 "steps": [ {"theme": "cream|navy", "num": "01" or "82%", "icon": "thermometer",
             "title": "When did you last <A>check your probe?</A>",          5-8 words
             "body": "One short line, 20 words max."}, ...],                 2 to 4 steps
 "cta": {"save": "Save this for your next inspection",
         "title": "Find the gaps <D>before the EHO does.</D>",
         "body": "Mock EHO inspection, £395. Birmingham & West Midlands."}
}
Instagram slides are 1080x1350. TikTok slides are designed natively at 1080x1920, with text kept
clear of TikTok's buttons (right edge) and caption (bottom).
Icons: thermometer clipboard handwash allergen fridge calendar warning tick label chart pound search
"""
import json, sys, os

spec = json.load(open(sys.argv[1])); out = sys.argv[2]
os.makedirs(out + '/html', exist_ok=True)
ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
FONTS = os.path.abspath(os.path.dirname(__file__) + '/fonts.css')
NAVY, CREAM, OLIVE, LIME, RUST = '#1B2338', '#F1EFE6', '#739543', '#C9D45C', '#A8432F'

def svg(name, col):
    s = f'fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'
    p = {
     'thermometer': '<path d="M42 14a8 8 0 0 1 16 0v46a16 16 0 1 1-16 0z"/><path d="M50 40v28"/><circle cx="50" cy="73" r="6"/>',
     'clipboard': '<rect x="22" y="18" width="56" height="70" rx="8"/><rect x="36" y="10" width="28" height="16" rx="5"/><path d="M34 46h32M34 60h32M34 74h20"/>',
     'handwash': '<path d="M50 14c14 18 22 30 22 42a22 22 0 0 1-44 0c0-12 8-24 22-42z"/><path d="M40 60a10 10 0 0 0 10 10"/>',
     'allergen': '<path d="M50 88V30"/><path d="M50 30c-8-4-12-10-12-18 8 2 12 8 12 18zM50 30c8-4 12-10 12-18-8 2-12 8-12 18z"/><path d="M50 50c-9-3-14-10-14-18 9 1 14 8 14 18zM50 50c9-3 14-10 14-18-9 1-14 8-14 18zM50 70c-9-3-14-10-14-18 9 1 14 8 14 18zM50 70c9-3 14-10 14-18-9 1-14 8-14 18z"/>',
     'fridge': '<rect x="26" y="10" width="48" height="80" rx="8"/><path d="M26 40h48M36 22v8M36 52v14"/>',
     'calendar': '<rect x="16" y="20" width="68" height="64" rx="8"/><path d="M16 38h68M34 12v14M66 12v14"/><path d="M34 54h8M50 54h8M66 54h2M34 68h8M50 68h8"/>',
     'warning': '<path d="M50 14 88 82H12z"/><path d="M50 40v20"/><circle cx="50" cy="70" r="2"/>',
     'tick': '<circle cx="50" cy="50" r="36"/><path d="m34 51 11 11 22-24"/>',
     'label': '<path d="M14 50 50 14h34v34L48 84z"/><circle cx="68" cy="30" r="6"/>',
     'chart': '<path d="M16 84h68"/><rect x="24" y="52" width="12" height="24"/><rect x="44" y="36" width="12" height="40"/><rect x="64" y="22" width="12" height="54"/>',
     'pound': '<path d="M64 26a14 14 0 0 0-26 8v34c0 6-4 12-10 14h44M28 52h28"/>',
     'search': '<circle cx="44" cy="44" r="26"/><path d="m64 64 20 20"/>',
    }.get(name, '')
    return f'<svg viewBox="0 0 100 100" width="100%" height="100%" {s}>{p}</svg>'

def acc(s, a, d=NAVY):
    return s.replace('<A>', f'<span style="color:{a}">').replace('</A>', '</span>').replace('<D>', f'<span style="color:{d}">').replace('</D>', '</span>')

LOGO = f'<div style="width:72px;height:72px;border-radius:14px;background:#D6DE6E;display:flex;align-items:center;justify-content:center;font-family:Sora;font-weight:700;font-size:50px;line-height:1;color:{RUST};padding-bottom:9px;box-sizing:border-box;flex:none">p</div>'
N = len(spec['steps']) + 2
SERIES = spec.get('series', 'PEAR CONSULTANCY').upper()
# Cover shade by series: navy for kitchen/EHO topics, olive for producer/label topics, rust for results.
TONES = {'navy': ('27,35,56', NAVY, '#E3E6EE'), 'olive': ('46,64,24', '#2E4018', '#E8EDD9'), 'rust': ('92,32,22', '#5C2016', '#F1E1DC')}
SERIES_TONE = {'LAUNCH READY': 'olive', 'PRODUCER FILES': 'olive', 'LABEL CHECK': 'olive', 'REAL RESULTS': 'rust'}
TONE = spec.get('tone') or SERIES_TONE.get(SERIES, 'navy')

def frame(tt):
    # (height, pad top, pad right, pad bottom, pad left, scale)
    return (1920, 150, 170, 340, 80, 1.14) if tt else (1350, 70, 80, 70, 80, 1.0)

def topbar(fg, mute, i, pill_bg=None, pill_fg=None):
    tag = (f'<div style="font-family:\'IBM Plex Mono\';font-size:22px;letter-spacing:.16em;padding:12px 20px;border-radius:999px;background:{pill_bg};color:{pill_fg}">{SERIES}</div>'
           if pill_bg else f'<div style="font-family:\'IBM Plex Mono\';font-size:22px;letter-spacing:.16em;color:{mute}">{SERIES} · {i:02d}/{N:02d}</div>')
    return f'<div style="display:flex;justify-content:space-between;align-items:center">{LOGO}{tag}</div>'

def page(tt, bg, inner, extra_style=''):
    H, pt, pr, pb, pl, k = frame(tt)
    return (f'<div style="width:1080px;height:{H}px;box-sizing:border-box;padding:{pt}px {pr}px {pb}px {pl}px;'
            f'background:{bg};display:flex;flex-direction:column;font-family:Manrope;overflow:hidden;{extra_style}">{inner}</div>')

def cover(tt):
    c = spec['cover']; H, pt, pr, pb, pl, k = frame(tt)
    img = os.path.join(ROOT, c['image'])
    rgb, solid, subcol = TONES[TONE]
    bg = (f'linear-gradient(180deg,rgba({rgb},.72) 0%,rgba({rgb},.12) 22%,rgba({rgb},.18) 42%,rgba({rgb},.88) 66%,rgba({rgb},.98) 100%),' +
          (f"url('file://{img}') center bottom/auto 122% no-repeat, {solid}" if tt else f"url('file://{img}') center 40%/cover no-repeat, {solid}"))
    inner = (topbar('#fff', '#C8CEDB', 1, LIME, NAVY) +
             '<div style="flex-grow:1"></div>' +
             acc(f'<h1 style="margin:0 0 {int(28*k)}px;font-family:Sora;font-weight:600;font-size:{int(c.get("size",100)*k)}px;line-height:1.02;letter-spacing:-.03em;color:#fff">{c["title"]}</h1>', LIME) +
             f'<p style="margin:0 0 {int(40*k)}px;font-size:{int(38*k)}px;line-height:1.35;color:{subcol}">{c["sub"]}</p>' +
             f'<div style="font-family:\'IBM Plex Mono\';font-size:{int(24*k)}px;letter-spacing:.14em;color:{LIME}">SWIPE THROUGH →</div>')
    return page(tt, bg, inner)

def step(tt, s, i):
    H, pt, pr, pb, pl, k = frame(tt)
    navy = s.get('theme', 'cream') == 'navy'
    bg, fg, mute, ac, body = (NAVY, '#F4F2EA', '#AEB6C9', LIME, '#D3D7E2') if navy else (CREAM, NAVY, '#59607A', '#5E7F2C', '#3A4258')
    icon = (f'<div style="width:{int(120*k)}px;height:{int(120*k)}px;border-radius:28px;background:{"#252F4A" if navy else "#E4E1D4"};'
            f'padding:{int(22*k)}px;box-sizing:border-box;margin-bottom:{int(36*k)}px">{svg(s.get("icon",""), ac)}</div>') if s.get('icon') else ''
    numsize = 210 if len(s['num']) <= 3 else 170
    inner = (topbar(fg, mute, i) + '<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center">' + icon +
             f'<div style="font-family:Sora;font-weight:600;font-size:{int(numsize*k)}px;line-height:.95;letter-spacing:-.05em;color:{ac};margin-bottom:{int(26*k)}px">{s["num"]}</div>' +
             acc(f'<h2 style="margin:0 0 {int(30*k)}px;font-family:Sora;font-weight:600;font-size:{int(s.get("size",84)*k)}px;line-height:1.05;letter-spacing:-.03em;color:{fg}">{s["title"]}</h2>', ac) +
             f'<p style="margin:0;font-size:{int(40*k)}px;line-height:1.4;color:{body}">{s["body"]}</p></div>')
    return page(tt, bg, inner)

def cta(tt):
    c = spec['cta']; H, pt, pr, pb, pl, k = frame(tt)
    inner = (topbar('#fff', NAVY, N) + '<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center">' +
             f'<div style="align-self:flex-start;display:flex;align-items:center;gap:16px;font-family:\'IBM Plex Mono\';font-size:{int(23*k)}px;letter-spacing:.1em;padding:{int(16*k)}px {int(24*k)}px;border-radius:999px;background:{NAVY};color:{LIME};margin-bottom:{int(44*k)}px">'
             f'<span style="width:{int(30*k)}px;height:{int(30*k)}px;display:inline-block"><svg viewBox="0 0 100 100" width="100%" height="100%" fill="none" stroke="{LIME}" stroke-width="9" stroke-linejoin="round"><path d="M24 12h52v78L50 72 24 90z"/></svg></span>{c["save"].upper()}</div>' +
             acc(f'<h2 style="margin:0 0 {int(30*k)}px;font-family:Sora;font-weight:600;font-size:{int(c.get("size",92)*k)}px;line-height:1.04;letter-spacing:-.03em;color:#fff">{c["title"]}</h2>', NAVY) +
             f'<p style="margin:0 0 {int(48*k)}px;font-size:{int(38*k)}px;line-height:1.4;color:{NAVY}">{c["body"]}</p>' +
             f'<div style="padding:{int(34*k)}px {int(40*k)}px;border-radius:24px;background:{NAVY};display:flex;flex-direction:column;gap:{int(14*k)}px">'
             f'<div style="font-family:Sora;font-weight:600;font-size:{int(48*k)}px;color:{LIME}">pearconsultancy.com</div>'
             f'<div style="font-family:\'IBM Plex Mono\';font-size:24px;letter-spacing:.06em;color:#D3D7E2">07309 099348 · Birmingham &amp; West Midlands</div></div></div>')
    return page(tt, OLIVE, inner)

head = f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{FONTS}"><style>body{{margin:0}}</style></head><body>'
for tt, pre in ((False, 'ig'), (True, 'tt')):
    slides = [cover(tt)] + [step(tt, s, i + 2) for i, s in enumerate(spec['steps'])] + [cta(tt)]
    for i, b in enumerate(slides, 1):
        open(f'{out}/html/{pre}-{i}.html', 'w').write(head + b + '</body></html>')
print(N)
