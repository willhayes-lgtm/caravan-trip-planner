from pathlib import Path
import subprocess,tempfile,re
p=Path('public/app.js'); h=Path('public/index.html'); css=Path('public/trip-cards-v2.css')
s=p.read_text(); html=h.read_text(); marker='/* trip cards v2 */'
if marker not in s:
 start=s.index('  const activities=String(t.activities')
 end=s.index(" }).join('')||'<p>No trips match",start)
 s=s[:start]+Path('trip_card_renderer.txt').read_text()+s[end:]
if 'trip-cards-v2.css' not in html:
 assert '</head>' in html
 html=html.replace('</head>','<link rel="stylesheet" href="trip-cards-v2.css?v=1">\n</head>',1)
assert css.exists()
with tempfile.TemporaryDirectory() as d:
 q=Path(d)/'app.js';q.write_text(s);subprocess.run(['node','--check',str(q)],check=True)
p.write_text(s);h.write_text(html)
print('Trip cards installed; JavaScript syntax passed.')
