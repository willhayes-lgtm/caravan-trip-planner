from pathlib import Path
import subprocess,tempfile
p=Path('public'); changes={}
def edit(name, fn):
 f=p/name; old=f.read_text(); changes[f]=fn(old)
def once(s,a,b):
 if b in s:return s
 if s.count(a)!=1:raise SystemExit('Unexpected source: '+a[:100])
 return s.replace(a,b,1)
edit('index.html',lambda s:once(once(s,'</head>','<link rel="stylesheet" href="/mobile-ux-final.css?v=1"></head>'),'</body>','<script src="/mobile-ux-final.js?v=1" defer></script></body>'))
def app(s):
 s=once(s,'${photo(t)}<div class="trip-body tc-body">','<div class="release-photo">${photo(t)}${!past&&!cancelled?`<span class="release-countdown trip-countdown" data-trip-id="${safe(t.id)}">${daysToGo(t)}</span>`:``}</div><div class="trip-body tc-body">')
 s=s.replace('${!past&&!cancelled?fact(\'calendar\',`<span class="trip-countdown" data-trip-id="${safe(t.id)}">${daysToGo(t)}</span>`):\'\'}','')
 s=once(s,"${Number(x.purchased)?'✓':'○'}","${Number(x.purchased)?'Undo purchase':'✓ Mark purchased'}")
 s=s.replace('role="checkbox" aria-checked="${!!Number(x.purchased)}"','aria-pressed="${!!Number(x.purchased)}"')
 s=once(s,'<p class="meta">From Lymm Marina: ${w.distance_miles!=null?safe(w.distance_miles)+\' miles\':\'Distance not entered\'} · ${w.drive_minutes!=null?safe(w.drive_minutes)+\' minutes\':\'Drive time not entered\'}</p>',"${w.distance_miles!=null||w.drive_minutes!=null?`<p class=\"meta\">${[w.distance_miles!=null?safe(w.distance_miles)+' miles':null,w.drive_minutes!=null?safe(w.drive_minutes)+' minutes':null].filter(Boolean).join(' · ')}</p>`:''}")
 return s
edit('app.js',app)
def maintenance(s):
 s=once(s,"if(!r.ok)throw Error(j.error||'Request failed');","if(!r.ok){const e=Error(j.error||'Request failed');e.status=r.status;e.endpoint=path;throw e;}")
 return once(s,"catch(e){q('#maintenanceError').textContent=e.message;}","catch(e){q('#maintenanceError').textContent=e.status===401?'Unable to refresh '+e.endpoint+'. Please reload or sign in again.':e.message;}")
edit('maintenance.js',maintenance)
for f,s in list(changes.items()):
 if f.suffix=='.js':
  with tempfile.NamedTemporaryFile(suffix='.js',mode='w') as t:
   t.write(s);t.flush();subprocess.run(['node','--check',t.name],check=True)
for f,s in changes.items():
 if f.suffix=='.js': s=s # cache bust in index below
 changes[f]=s
idx=p/'index.html';import re
changes[idx]=re.sub(r'(/(?:app|maintenance)\.js)\?v=[^" ]+',r'\1?v=mobile-ux-final-1',changes[idx])
for f,s in changes.items():f.write_text(s)
print('Mobile UX installed; modified JavaScript passed syntax checks.')
