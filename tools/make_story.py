"""Pear Instagram story (1080x1920).
Usage: python3 tools/make_story.py OUT.jpg IMAGE "PILL" "Title with <A>accent</A>" "Sub line" "CTA" [navy|olive|rust]
IMAGE is a path relative to the repo root (a cover photo or a rendered slide)."""
import sys, os, subprocess
out, img, pill, title, sub, cta = sys.argv[1:7]
rgb = {"navy":"27,35,56","olive":"46,64,24","rust":"92,32,22"}[sys.argv[7] if len(sys.argv) > 7 else "navy"]
ROOT = os.path.abspath(os.path.dirname(__file__) + '/..')
title = title.replace('<A>', '<span>').replace('</A>', '</span>')
html = f"""<html><head><link rel="stylesheet" href="file://{ROOT}/tools/fonts.css"><style>
body{{margin:0}}
.s{{width:1080px;height:1920px;overflow:hidden;position:relative;color:#fff;
background:linear-gradient(180deg,rgba({rgb},.55) 0%,rgba({rgb},.15) 25%,rgba({rgb},.35) 45%,rgba({rgb},.92) 65%,rgba({rgb},.98) 100%),url('file://{ROOT}/{img}') center/cover}}
.logo{{position:absolute;top:240px;left:90px;width:84px;height:84px;border-radius:20px;background:#C9D45C;color:#A8432F;font:800 60px Sora;display:flex;align-items:center;justify-content:center}}
.brand{{position:absolute;top:268px;left:196px;font:500 26px 'IBM Plex Mono';letter-spacing:4px;color:#F1EFE6}}
.box{{position:absolute;left:90px;right:90px;bottom:160px}}
.pill{{display:inline-block;background:#C9D45C;color:#1B2338;font:700 30px 'IBM Plex Mono';letter-spacing:3px;padding:14px 28px;border-radius:40px}}
h1{{font:700 96px/1.05 Sora;margin:40px 0 0;letter-spacing:-2px}} h1 span{{color:#C9D45C}}
p{{font:500 40px/1.35 Manrope;color:#F1EFE6;margin:36px 0 0}}
.cta{{margin-top:56px;display:inline-block;border:3px solid #C9D45C;color:#C9D45C;font:700 40px Manrope;padding:22px 40px;border-radius:60px}}
</style></head><body><div class="s"><div class="logo">p</div><div class="brand">PEAR CONSULTANCY</div>
<div class="box"><div class="pill">{pill}</div><h1>{title}</h1><p>{sub}</p><div class="cta">{cta}</div></div></div></body></html>"""
h = os.path.abspath(out) + '.html'; open(h, 'w').write(html)
js = f"""const {{chromium}}=require('playwright-core');const fs=require('fs');
const exe=['/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser'].find(p=>fs.existsSync(p));
(async()=>{{const b=await chromium.launch({{executablePath:exe,args:['--no-sandbox']}});const p=await b.newPage();
await p.setViewportSize({{width:1080,height:1920}});await p.goto('file://{h}');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({{path:'{os.path.abspath(out)}',type:'jpeg',quality:90}});await b.close();}})();"""
subprocess.run(['node', '-e', js], cwd=ROOT + '/tools', check=True); os.remove(h)
