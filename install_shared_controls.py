from pathlib import Path
import re, subprocess
p=Path('public'); changes={}
for name in ['index.html','ux-dashboard-v2.js','mobile-checklist-focus.js','planner-icons.js']:
    f=p/name; s=f.read_text(); old=s
    if name=='index.html':
        s=re.sub(r'<script\b[^>]*src="/compact-payload-pin\.js[^\"]*"[^>]*></script>','',s)
        if '/shared-controls.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/shared-controls.css?v=1"></head>')
        if '/shared-controls.js' not in s:s=s.replace('</body>','<script src="/shared-controls.js?v=1" defer></script></body>')
        for asset in ['ux-dashboard-v2.js','mobile-checklist-focus.js','planner-icons.js']:
            s=re.sub(r'(/'+re.escape(asset)+r')(?:\?[^\"]*)?"',r'\1?v=shared-controls-1"',s)
    elif name=='ux-dashboard-v2.js':
        s=s.replace("btn.textContent=pins.includes(key)?'✓ Added to my dashboard':'+ Add to my dashboard';",'')
    elif name=='mobile-checklist-focus.js':
        s=re.sub(r"^.*if\(b&&mobile\.matches\)b\.textContent=.*$",'',s,flags=re.M)
        s=re.sub(r'^.*const pinButton=.*new MutationObserver.*$', '',s,flags=re.M)
        s=re.sub(r'^.*window\.addEventListener\(\'planner:navigate\'.*top\.append\(b\).*$', " window.addEventListener('planner:navigate',()=>requestAnimationFrame(place));",s,flags=re.M)
    else:
        s=s.replace(".forEach(el=>{let label=clean(el.textContent),a=", ".forEach(el=>{if(el.id==='uxPinCurrent')return;let label=clean(el.textContent),a=")
    if s!=old:changes[f]=s
for f,s in changes.items():
    if f.suffix=='.js':subprocess.run(['node','--check'],input=s,text=True,check=True)
subprocess.run(['node','--check',str(p/'shared-controls.js')],check=True)
for f,s in changes.items():f.write_text(s)
print('Shared controls installed; JavaScript syntax checks passed.')
