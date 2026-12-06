from pathlib import Path
import re, subprocess
p=Path('public/index.html'); s=p.read_text()
assert 'id="tripsPage"' in s and 'class="filters-disclosure"' in s and 'id="add"' in s, 'Unexpected trip markup; no changes made'
for f in ('trip-toolbar.css','trip-toolbar.js'):
 assert (p.parent/f).is_file(), f'Missing public/{f}'
subprocess.run(['node','--check','public/trip-toolbar.js'],check=True)
for tag, end, name in [('<link rel="stylesheet" href="/trip-toolbar.css?v=1">','</head>','trip-toolbar.css'),('<script src="/trip-toolbar.js?v=1" defer></script>','</body>','trip-toolbar.js')]:
 if name not in s:
  assert s.count(end)==1
  s=s.replace(end,tag+end)
p.write_text(s)
print('Trip toolbar installed')
