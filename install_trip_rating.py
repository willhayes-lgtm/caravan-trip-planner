from pathlib import Path
p=Path('public/index.html')
s=p.read_text()
for name, marker, tag in [('trip-rating.css','</head>','<link rel="stylesheet" href="/trip-rating.css?v=1">'),('trip-rating.js','</body>','<script src="/trip-rating.js?v=1" defer></script>')]:
    if not (p.parent/name).is_file(): raise SystemExit(f'Missing public/{name}')
    if tag not in s:
        if marker not in s: raise SystemExit(f'Missing {marker}')
        s=s.replace(marker,tag+'\n'+marker,1)
p.write_text(s)
print('Trip rating installed.')
