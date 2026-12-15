# run once per session from repo root
cd tools && [ -d node_modules ] || npm i --silent @fontsource/sora @fontsource/manrope @fontsource/ibm-plex-mono playwright-core >/dev/null 2>&1
python3 - <<'P'
import os
fam={'Sora':('sora',[500,600,700]),'Manrope':('manrope',[400,500,600]),'IBM Plex Mono':('ibm-plex-mono',[400,500])}
css=''
for n,(d,ws) in fam.items():
  for w in ws:
    f=os.path.abspath(f'node_modules/@fontsource/{d}/files/{d}-latin-{w}-normal.woff2')
    css+=f"@font-face{{font-family:'{n}';font-weight:{w};src:url(file://{f}) format('woff2')}}\n"
open('fonts.css','w').write(css)
P
