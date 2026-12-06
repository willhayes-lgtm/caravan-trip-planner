from pathlib import Path
import re, subprocess, sys
p=Path('public/index.html')
for f in ['trip-spacing.css','wishlist-order.css','wishlist-order.js','caravan-drag.js']:
    if not (p.parent/f).is_file(): raise SystemExit('Missing public/'+f)
subprocess.run(['node','--check','public/wishlist-order.js'],check=True)
subprocess.run(['node','--check','public/caravan-drag.js'],check=True)
if 'mce-reorder' not in Path('public/checklists.js').read_text(): raise SystemExit('Checklist reorder integration missing; no HTML changes made.')
s=p.read_text(encoding='utf-8')
if not re.search('</head>',s,re.I) or not re.search('</body>',s,re.I): raise SystemExit('Missing HTML closing tags')
for f in ['trip-spacing.css','wishlist-order.css']:
    s=re.sub(r'<link\b[^>]*href=["\']/?'+re.escape(f)+r'(?:\?[^"\']*)?["\'][^>]*>\s*','',s,flags=re.I)
    s=re.sub('</head>',f'<link rel="stylesheet" href="/{f}?v=20261206-3">\n</head>',s,count=1,flags=re.I)
s=re.sub(r'<script\b[^>]*src=["\']/?wishlist-order\.js(?:\?[^"\']*)?["\'][^>]*>\s*</script>\s*','',s,flags=re.I)
s=re.sub('</body>','<script src="/wishlist-order.js?v=20261206-3"></script>\n</body>',s,count=1,flags=re.I)
s=re.sub(r'<script\b[^>]*src=["\']/?caravan-drag\.js(?:\?[^"\']*)?["\'][^>]*>\s*</script>\s*','',s,flags=re.I)
s=re.sub('</body>','<script src="/caravan-drag.js?v=20261206-3"></script>\n</body>',s,count=1,flags=re.I) if False else s.replace('</body>','<script src="/caravan-drag.js?v=20261206-3"></script>\n</body>')
p.write_text(s,encoding='utf-8')
print('Trip spacing and wishlist release installed')
