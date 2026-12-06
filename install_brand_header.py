from pathlib import Path
import re
p=Path('public/index.html')
s=p.read_text()
for asset in ['public/brand-header.css','public/brand-header.js','functions/api/household-settings.js']:
    if not Path(asset).is_file(): raise SystemExit('Missing '+asset)
old='<div><span class="eyebrow">THE HAYES FAMILY</span><h1>🚐 Caravan Trip Planner</h1><p>2027 holidays, bookings & budgets in one place.</p></div>'
new='<div class="planner-brand"><h1>My Caravan Planner</h1><span class="planner-household">The Hayes Family</span></div>'
if old in s: s=s.replace(old,new,1)
elif new not in s: raise SystemExit('Header markup changed; no files modified')
s=re.sub(r'<title>[^<]*</title>','<title>My Caravan Planner</title>',s,count=1)
for marker,tag,asset in [('</head>','<link rel="stylesheet" href="/brand-header.css?v=20261206-1">','brand-header.css'),('</body>','<script src="/brand-header.js?v=20261206-1" defer></script>','brand-header.js')]:
    if asset not in s:
        if marker not in s: raise SystemExit('Missing '+marker)
        s=s.replace(marker,tag+'\n'+marker,1)
p.write_text(s)
print('Brand header installed')
