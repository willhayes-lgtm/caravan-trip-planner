from pathlib import Path
p = Path('public/index.html')
asset = Path('public/profile-white-sections.css')
assert asset.is_file(), 'Upload public/profile-white-sections.css first'
s = p.read_text(encoding='utf-8')
tag = '<link rel="stylesheet" href="/profile-white-sections.css?v=1">'
if tag not in s:
    assert '</head>' in s, 'Missing closing head tag'
    p.write_text(s.replace('</head>', tag + '\n</head>', 1), encoding='utf-8')
print('White profile sections installed.')
