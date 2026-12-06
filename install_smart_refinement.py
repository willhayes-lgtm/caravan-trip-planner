from pathlib import Path
import re
p=Path('public/phase2.js');s=p.read_text();a=s.index("$('#payloadItems').innerHTML=");b=s.index('\nfunction openService',a)
new=r'''const filter=document.querySelector('#smartPositionFilter')?.value||'all';const shown=payload.filter(x=>($('#showIncluded').checked||!x.included_in_miro)&&(filter==='all'||(x.position||'unassigned')===filter));
const pencil='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m16 5 3 3M4 20l4-1 12-12-3-3L5 16Z"/></svg>',bin='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M8 6V4h8v2m3 0-1 14H6L5 6m5 4v7m4-7v7"/></svg>';
$('#payloadItems').innerHTML=shown.length?shown.map(x=>`<article class="record smart-item"><div class="smart-name"><h3>${esc(x.title)}</h3><div class="meta">${esc(x.category)} · ${esc(({fitted:'Permanently fitted',stored:'Stored onboard',trip:'Trip equipment'})[x.equipment_type]||'Trip equipment')}${x.included_in_miro?' · Included in MIRO':''}</div></div><div class="smart-weight"><strong>${kg(x.weight_kg*x.quantity)}</strong><small>${esc(x.quantity)} × ${kg(x.weight_kg)}</small></div><div class="smart-location"><div class="smart-position-label">${x.position&&x.position!=='unassigned'?'Storage position':'Position unassigned'}</div><div class="smart-positions" role="group" aria-label="Storage position for ${esc(x.title)}">${['front','mid','rear'].map(z=>`<button type="button" data-smart-position="${z}" data-smart-id="${esc(x.id)}" aria-pressed="${x.position===z}">${z[0].toUpperCase()+z.slice(1)}</button>`).join('')}</div></div><label class="smart-packed"><input type="checkbox" data-packed="${esc(x.id)}" ${x.packed?'checked':''} aria-label="${esc(x.title)} onboard"><span>${x.packed?'Onboard':'Offboard'}</span></label><div class="smart-actions"><button type="button" data-payload-edit="${esc(x.id)}" aria-label="Edit ${esc(x.title)}" title="Edit">${pencil}</button><button type="button" class="danger" data-payload-delete="${esc(x.id)}" aria-label="Delete ${esc(x.title)}" title="Delete">${bin}</button></div></article>`).join(''):'<div class="empty">No items match this filter.</div>'}
'''
s=s[:a]+new+s[b:]
anchor="document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;"
if anchor not in s:raise SystemExit('Click handler not found')
if 'function smartFilterInit()' not in s:
 s=s.replace(anchor,'''function smartFilterInit(){const list=$('#payloadItems');if(!list||$('#smartPositionFilter'))return;const bar=document.createElement('div');bar.className='smart-filter';bar.innerHTML='<label for="smartPositionFilter">Storage position</label><select id="smartPositionFilter"><option value="all">All positions</option><option value="front">Front</option><option value="mid">Mid</option><option value="rear">Rear</option><option value="unassigned">Unassigned</option></select>';list.before(bar);$('#smartPositionFilter').addEventListener('change',render)}smartFilterInit();
'''+anchor+'''if(b.dataset.smartFilter){$('#smartPositionFilter').value=b.dataset.smartFilter;render();$('#smartPositionFilter').scrollIntoView({block:'center',behavior:'smooth'});return}if(b.dataset.smartPosition){const item=payload.find(x=>String(x.id)===b.dataset.smartId);if(!item)return;const card=b.closest('.smart-item');card.querySelectorAll('button,input').forEach(el=>el.disabled=true);try{await api('payload','PUT',{...item,position:b.dataset.smartPosition});await refresh()}catch(err){alert(err.message);card.querySelectorAll('button,input').forEach(el=>el.disabled=false)}return}''',1)
# Verify and update both entry points, including unified index.
updates={}
for h in [Path('public/index.html'),Path('public/phase2.html')]:
 if not h.exists():continue
 t=h.read_text();t=re.sub(r'(/(?:phase2|smart-loading)\.js)(?:\?[^"\']*)?(?=["\'])',r'\1?v=smart-refinement-20261206',t)
 tag='<link rel="stylesheet" href="/smart-refinement.css?v=20261206-1">'
 if tag not in t:
  if '</head>' not in t:raise SystemExit('Missing head in '+str(h))
  t=t.replace('</head>',tag+'</head>',1)
 updates[h]=t
if not updates or not Path('public/smart-loading.js').exists() or not Path('public/smart-refinement.css').exists():raise SystemExit('Missing release files')
p.write_text(s)
for h,t in updates.items():h.write_text(t)
print('Smart refinement installed; no database migration required.')
