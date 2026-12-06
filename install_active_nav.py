from pathlib import Path
p = Path('public/index.html')
asset = Path('public/active-nav.css')
if not p.is_file() or not asset.is_file():
    raise SystemExit('Run from repository root with public/active-nav.css uploaded.')
s = p.read_text(encoding='utf-8')
tag = '<link rel="stylesheet" href="/active-nav.css?v=20261206-1">'
if tag not in s:
    if s.count('</head>') != 1:
        raise SystemExit('Expected exactly one closing head tag; no changes made.')
    p.write_text(s.replace('</head>', tag + '\n</head>', 1), encoding='utf-8')
print('Active navigation styling installed.')
