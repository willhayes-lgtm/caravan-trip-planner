from pathlib import Path
p=Path('public/index.html')
s=p.read_text()
for name, tag, end in [('payload-morph.css','<link rel="stylesheet" href="/payload-morph.css?v=1">','</head>'),('payload-morph.js','<script src="/payload-morph.js?v=1" defer></script>','</body>')]:
    assert (p.parent/name).is_file(), name
    if '/'+name not in s:
        assert end in s, end
        s=s.replace(end,tag+'\n'+end,1)
p.write_text(s)
print('Payload morph installed.')
