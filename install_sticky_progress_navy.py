from pathlib import Path
import re
import subprocess
import tempfile
root = Path(__file__).resolve().parent / 'public'
index = root / 'index.html'
js = root / 'compact-payload-pin.js'
css = root / 'sticky-progress-navy.css'
assert css.is_file(), 'Upload public/sticky-progress-navy.css first'
h = index.read_text()
s = js.read_text()
old = "const usage=$('.payload-usage-label',hero)?.textContent||'';"
new = "const usage=($('.payload-usage-label',hero)?.textContent||'').replace(/(used)\\s*(?=\\d)/i,'$1 ');"
if old in s:
    s = s.replace(old,new,1)
elif new not in s:
    raise SystemExit('Unexpected payload script version; no changes made.')
old = "set($('.compact-payload-used',compact),usage);"
new = "set($('.compact-payload-used',compact),usage);"
# Keep existing text-only updates and numeric progress calculation intact.
assert old in s, 'Unexpected compact usage markup'
link = '<link rel="stylesheet" href="/sticky-progress-navy.css?v=20261206-1">'
if link not in h:
    assert h.count('</head>') == 1
    h = h.replace('</head>',link+'</head>',1)
h,n = re.subn(r'(/compact-payload-pin\.js)\?v=[^"\']+',r'\1?v=20261206-navy1',h)
assert n == 1, 'Expected exactly one compact payload script reference'
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'check.js'; p.write_text(s)
    subprocess.run(['node','--check',str(p)],check=True)
js.write_text(s)
index.write_text(h)
print('Navy sticky payload installed; JavaScript syntax checked.')
