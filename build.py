from pathlib import Path
from base64 import b64encode
root=Path(__file__).resolve().parent
html=(root/'template.html').read_text(encoding='utf-8')
for key in ['FONTS','ICON','ART','T0','T1','T2','T3']:
    asset=root/'assets'/(key+('.css' if key=='FONTS' else '.svg'))
    html=html.replace('@'+key+'@',asset.read_text(encoding='utf-8'))
for key in ['CN','EN']:
    html=html.replace('@'+key+'@',b64encode((root/'poems'/(key+'.html')).read_bytes()).decode())
(root/'public').mkdir(exist_ok=True)
(root/'public'/'index.html').write_bytes(html.encode('utf-8'))
