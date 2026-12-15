"""Pear Consultancy carousel builder.
Usage: python3 tools/make_post.py spec.json OUTDIR
spec.json = {
 "cover": {"theme":"olive|navy|cream","label":"FOOD PRODUCERS / SHELF LIFE","title":"Your shelf life is probably <A>a guess.</A>","sub":"..."},
 "steps": [{"theme":"cream","label":"STEP 01","num":"01","title":"... <A>accent words</A>","body":"...","chips":["a","b"]}, ...],   (2 to 4 steps)
 "cta": {"label":"LAUNCHING A PRODUCT?","title":"White words <D>navy words.</D>","body":"..."}
}
Writes OUTDIR/html/ig-N.html, tt-N.html. Then run: node tools/shot.js OUTDIR N
Brand: navy #1B2338, cream #F1EFE6, olive #739543, lime #C9D45C/#D6DE6E. Fonts Sora (headings), Manrope (body), IBM Plex Mono (labels).
"""
import re, json,sys,os,html
spec=json.load(open(sys.argv[1])); out=sys.argv[2]; os.makedirs(out+'/html',exist_ok=True)
LOGO='<div style="width:76px;height:76px;border-radius:14px;background:#D6DE6E;display:flex;align-items:center;justify-content:center;font-family:Sora;font-weight:700;font-size:52px;line-height:1;color:#A8432F;padding-bottom:10px;box-sizing:border-box">p</div>'
T={'navy':dict(bg='#1B2338',fg='#F4F2EA',mute='#AEB6C9',body='#D3D7E2',rule='#39425C',acc='#C9D45C',chipbg='#C9D45C',chipfg='#1B2338'),
'cream':dict(bg='#F1EFE6',fg='#1B2338',mute='#59607A',body='#3A4258',rule='#D5D2C6',acc='#5E7F2C',chipbg='#1B2338',chipfg='#F4F2EA'),
'olive':dict(bg='#739543',fg='#FFFFFF',mute='#1B2338',body='#1B2338',rule='#5C7C33',acc='#1B2338',chipbg='#1B2338',chipfg='#F4F2EA')}
steps=spec['steps']; N=len(steps)+2
def acc(s,t): return s.replace('<A>',f'<span style="color:{t["acc"]}">').replace('</A>','</span>').replace('<D>','<span style="color:#1B2338">').replace('</D>','</span>')
def slide(t,label,inner,left,i):
  return f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px 80px;background:{t["bg"]};color:{t["fg"]};display:flex;flex-direction:column;font-family:Manrope">
<div style="display:flex;justify-content:space-between;align-items:center">{LOGO}<div style="font-family:'IBM Plex Mono';font-size:22px;letter-spacing:.22em;color:{t["mute"]}">PEAR CONSULTANCY</div></div>
<div style="flex-grow:1;display:flex;flex-direction:column;justify-content:center;gap:38px">
<div style="font-family:'IBM Plex Mono';font-size:22px;letter-spacing:.2em;color:{t["mute"]};padding-bottom:24px;border-bottom:1px solid {t["rule"]}">{label}</div>
{inner}</div>
<div style="display:flex;justify-content:space-between;padding-top:28px;border-top:1px solid {t["rule"]};font-family:'IBM Plex Mono';font-size:22px;letter-spacing:.12em;color:{t["mute"]}"><span>{left}</span><span>{i:02d} / {N:02d}</span></div></div>'''
S=[]; c=spec['cover']; t=T[c['theme']]
S.append(slide(t,c['label'],acc(f'<h1 style="margin:0;font-family:Sora;font-weight:600;font-size:{c.get("size",100)}px;line-height:1.03;letter-spacing:-.03em">{c["title"]}</h1>',t)+f'<p style="margin:0;font-size:36px;line-height:1.4;color:{t["body"]}">{c["sub"]}</p>','Swipe through →',1))
for k,s in enumerate(steps):
  t=T[s['theme']]
  chips=''.join(f'<span style="font-family:\'IBM Plex Mono\';font-size:22px;padding:12px 22px;border-radius:999px;background:{t["chipbg"]};color:{t["chipfg"]}">{x}</span>' for x in s.get('chips',[]))
  inner=f'<div style="font-family:Sora;font-weight:600;font-size:150px;line-height:1;letter-spacing:-.04em;color:{t["acc"]}">{s["num"]}</div>'+acc(f'<h2 style="margin:0;font-family:Sora;font-weight:600;font-size:76px;line-height:1.06;letter-spacing:-.03em">{s["title"]}</h2>',t)+f'<p style="margin:0;font-size:34px;line-height:1.45;color:{t["body"]}">{s["body"]}</p><div style="display:flex;gap:14px;flex-wrap:wrap">{chips}</div>'
  S.append(slide(t,s['label'],inner,'pearconsultancy.com',k+2))
c=spec['cta']; t=T['olive']
S.append(slide(t,c['label'],acc(f'<h2 style="margin:0;font-family:Sora;font-weight:600;font-size:86px;line-height:1.05;letter-spacing:-.03em;color:#fff">{c["title"]}</h2>',t)+f'<p style="margin:0;font-size:34px;line-height:1.45;color:#1B2338">{c["body"]}</p><div style="padding:36px 40px;border-radius:24px;background:#1B2338;display:flex;flex-direction:column;gap:18px"><div style="font-family:Sora;font-weight:600;font-size:48px;color:#C9D45C">pearconsultancy.com</div><div style="display:flex;justify-content:space-between;font-family:\'IBM Plex Mono\';font-size:24px;letter-spacing:.08em;color:#D3D7E2"><span>07309 099348</span><span>Birmingham &amp; West Midlands</span></div></div>','Link in bio',N))
fonts=os.path.abspath(os.path.dirname(__file__)+'/fonts.css')
head=f'<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{fonts}"><style>body{{margin:0}}</style></head><body>'
for i,b in enumerate(S,1):
  open(f'{out}/html/ig-{i}.html','w').write(head+b+'</body></html>')
  bg=re.search(r'background:(#[0-9A-Fa-f]{6})',b).group(1)  # TikTok bands match the slide's own colour
  open(f'{out}/html/tt-{i}.html','w').write(head+f'<div style="width:1080px;height:1920px;background:{bg};display:flex;align-items:center;justify-content:center">{b}</div></body></html>')
print(N)
