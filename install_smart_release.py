from pathlib import Path
import re, subprocess, tempfile
files={p:Path(p).read_text() for p in ['public/index.html','public/phase2.html','public/phase2.js','public/checklists.js','functions/api/payload.js']}
def replace(s,a,b):
 if a not in s: raise SystemExit('Missing expected anchor: '+a[:100])
 return s.replace(a,b,1)
for p in ['public/index.html','public/phase2.html']:
 s=files[p]
 if 'name="position"' not in s:
  a=s.index('<form id="payloadForm">'); b=s.index('</form>',a); part=s[a:b];part=replace(part,'<label class="checklabel">','<label>Position in caravan<select name="position"><option value="unassigned">Unassigned</option><option value="front">Front</option><option value="mid">Mid / near axle</option><option value="rear">Rear</option></select></label><label class="checklabel">');s=s[:a]+part+s[b:]
 if p.endswith('index.html') and 'smart-close' not in s:
  s=replace(s,'<h2 id="towingTitle">','<button type="button" class="smart-close" aria-label="Close towing journey" onclick="this.closest(\'dialog\').close()">×</button><h2 id="towingTitle">');s=replace(s,'name="miles" type="number"','name="miles" inputmode="decimal" type="number"')
 if 'smart-release.css' not in s:s=replace(s,'</head>','<link rel="stylesheet" href="/smart-release.css?v=20261204"> </head>')
 if 'smart-loading.js' not in s:s=replace(s,'</body>','<script src="/smart-loading.js?v=20261204" defer></script></body>')
 s=re.sub(r'(/(?:phase2|checklists)\.js\?v=)[^"\']+',r'\g<1>smart-20261204',s);files[p]=s
p='public/phase2.js';s=files[p]
if 'window.smartLoadingData' not in s:
 s=replace(s,"$('#payloadSummary').innerHTML=","window.smartLoadingData=[payload,profile];if(window.drawSmartLoading)window.drawSmartLoading(payload,profile);\n$('#payloadSummary').innerHTML=")
 s=replace(s,"$('#payloadFormTitle').textContent=","f.elements.namedItem('position').value=s?.position||'unassigned';$('#payloadFormTitle').textContent=")
 s=replace(s,"'packed','equipment_type'];","'packed','equipment_type','position'];")
 s=replace(s,"candidates.push({title,","candidates.push({position:['front','mid','rear'].includes(row.position)?row.position:'unassigned',title,")
 s=replace(s,'${esc(x.title)}</h3><div class="meta">','${esc(x.title)}</h3><div class="smart-position">${esc(({front:"Front",mid:"Mid / near axle",rear:"Rear"})[x.position]||"Position unassigned")}</div><div class="meta">')
files[p]=s
p='functions/api/payload.js';s=files[p]
if "'position'" not in s:
 s=replace(s,"'equipment_type'];","'equipment_type','position'];")
 s=replace(s,'return {title,category,','return {position:[\'front\',\'mid\',\'rear\'].includes(v.position)?v.position:\'unassigned\',title,category,')
 # Preserve position for older clients that omit it on update.
 s=replace(s,'const v=normal(raw);','if(!Object.prototype.hasOwnProperty.call(raw,\'position\')){const old=await env.DB.prepare(\'SELECT position FROM caravan_payload_items WHERE id=?\').bind(id).first();raw.position=old?.position;}const v=normal(raw);')
files[p]=s
p='public/checklists.js';s=files[p]
if 'smart-remaining' not in s:
 s=replace(s,"const bar=progress.querySelector", "let remainingLabel=progress.querySelector('.smart-remaining');if(!remainingLabel){remainingLabel=document.createElement('div');remainingLabel.className='smart-remaining';progress.append(remainingLabel)}remainingLabel.textContent=count===its.length&&its.length?'All tasks completed':`${its.length-count} tasks remaining`;\n const bar=progress.querySelector")
files[p]=s
for p,s in files.items():
 if p.endswith('.js'):
  with tempfile.NamedTemporaryFile(suffix='.mjs',mode='w') as f:
   f.write(s);f.flush();subprocess.run(['node','--check',f.name],check=True)
for p,s in files.items():Path(p).write_text(s)
print('Release installed. Apply D1 migration before deploying.')
