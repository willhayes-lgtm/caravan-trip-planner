from pathlib import Path
for name in ('planner-icons.js','planner-icons.css'):
    if not Path('public',name).is_file(): raise SystemExit('Missing public/'+name)
p=Path('public/index.html'); s=p.read_text()
for end,tag in [('</head>','<link rel="stylesheet" href="/planner-icons.css?v=20261206-1">'),('</body>','<script src="/planner-icons.js?v=20261206-1" defer></script>')]:
    if end not in s: raise SystemExit('Missing '+end)
    if tag not in s: s=s.replace(end,tag+end,1)
p.write_text(s)
print('Installed central icon registry.')
