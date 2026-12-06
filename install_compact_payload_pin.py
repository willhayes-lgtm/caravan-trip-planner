from pathlib import Path
import re, subprocess
p=Path('public'); idx=p/'index.html'; s=idx.read_text()
if '/mobile-ux-final.js' not in s: raise SystemExit('Install the previous mobile UX release first.')
for name in ['mobile-ux-final.js','compact-payload-pin.js']: subprocess.run(['node','--check',str(p/name)],check=True)
# Retire only the competing shortcut controller; the original dashboard controller remains.
s=re.sub(r'<script\b[^>]*src=["\'][^"\']*compact-mobile-page-actions\.js[^"\']*["\'][^>]*>\s*</script>','',s,flags=re.I)
s=re.sub(r'(/mobile-ux-final\.js)(?:\?[^"\']*)?',r'\1?v=2',s)
if '/compact-payload-pin.css' not in s: s=s.replace('</head>','<link rel="stylesheet" href="/compact-payload-pin.css?v=1"></head>')
if '/compact-payload-pin.js' not in s: s=s.replace('</body>','<script src="/compact-payload-pin.js?v=1" defer></script></body>')
idx.write_text(s)
print('Compact payload and universal shortcut installed.')
