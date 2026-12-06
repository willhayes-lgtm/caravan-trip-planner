from pathlib import Path
p=Path('public/index.html')
s=p.read_text(encoding='utf-8')
for asset in ('editor-wishlist-polish.css','editor-wishlist-polish.js'):
    if not (p.parent/asset).is_file(): raise SystemExit(f'Missing public/{asset}')
for marker, asset, tag in [('</head>','editor-wishlist-polish.css','<link rel="stylesheet" href="/editor-wishlist-polish.css?v=20261206-1">'),('</body>','editor-wishlist-polish.js','<script src="/editor-wishlist-polish.js?v=20261206-1" defer></script>')]:
    if asset not in s:
        if marker not in s: raise SystemExit(f'Missing {marker}; index unchanged')
        s=s.replace(marker,tag+'\n'+marker,1)
p.write_text(s,encoding='utf-8')
print('Editor and wishlist polish installed.')
