/* Phase 1 standalone UI. Existing trip/maintenance modules remain untouched. */
(()=>{'use strict';
const $=s=>document.querySelector(s),esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
/* CARAVAN_DIMENSIONS_METRES_V1 */
const dimensionKeys=new Set(['length_mm','width_mm','height_mm']);
const metresFromMm=value=>value==null||value===''?'':String(Number((Number(value)/1000).toFixed(3)));
const mmFromMetres=value=>value==null||value===''?'':String(Math.round(Number(value)*1000));
const fieldDefs=[['Identity',[['make','Make'],['model','Model'],['model_year','Year','number'],['cris_reference','CRiS reference']]],['Dimensions & weights',[['length_mm','Length (m)','number'],['width_mm','Width (m)','number'],['height_mm','Height (m)','number'],['mtplm_kg','MTPLM (kg)','number'],['miro_kg','MIRO (kg)','number'],['noseweight_limit_kg','Nose-weight limit (kg)','number']]],['Running gear',[['axles','Axles','number'],['tyre_size','Tyre size'],['tyre_pressure_psi','Tyre pressure (PSI)','number'],['wheel_torque_nm','Wheel bolt torque (Nm)','number']]],['Onboard equipment',[['heating','Heating'],['fridge','Fridge'],['toilet','Toilet'],['battery','Battery'],['solar','Solar'],['motor_mover','Motor mover']]],['Insurance',[['insurance_provider','Insurer'],['insurance_policy_number','Policy number'],['insurance_start_date','Start date','date'],['insurance_expiry_date','Expiry date','date'],['insurance_contact','Contact number'],['insurance_details','Cover details']]],['Breakdown cover',[['breakdown_provider','Provider'],['breakdown_policy_number','Policy number'],['breakdown_start_date','Start date','date'],['breakdown_expiry_date','Expiry date','date'],['breakdown_contact','Assistance number'],['breakdown_details','Cover details']]],['Ownership',[['purchase_date','Purchase date','date'],['purchase_price','Purchase price (£)','number'],['warranty_notes','Warranty notes']]]];
let data={templates:[],items:[],runs:[],checks:[]},profile={},trips=[],active='departure',trip='',edit=false,run=null,loaded=false;
async function req(path,method='GET',body){const r=await fetch('/api/'+path,{method,headers:{'Content-Type':'application/json'},body:body?JSON.stringify(body):undefined});const j=await r.json();if(!r.ok)throw Error(j.error||'Request failed');return j;}
const alertError=e=>{$('#phaseError').textContent=e.message||String(e)};
function options(){return '<option value="">General checklist (not linked to a trip)</option>'+trips.filter(t=>t.status!=='cancelled').sort((a,b)=>a.start_date.localeCompare(b.start_date)).map(t=>`<option value="${esc(t.id)}">${esc(t.title)} · ${esc(t.start_date)}</option>`).join('');}
function getRun(){return data.runs.filter(r=>r.template_id===active).sort((a,b)=>b.sequence-a.sequence)[0]||null;}
function items(){return data.items.filter(x=>x.template_id===active).sort((a,b)=>a.sort_order-b.sort_order||a.title.localeCompare(b.title));}
function checked(){return new Set(data.checks.filter(c=>c.run_id===run?.id).map(c=>c.item_id));}
function draw(){if(!loaded)return;const its=items(),done=checked(),percent=its.length?Math.round(100*its.filter(x=>done.has(x.id)).length/its.length):0;
 $('#phaseTabs').innerHTML=data.templates.map(t=>`<button type="button" data-template="${esc(t.id)}" class="${t.id===active?'active':''}" aria-pressed="${t.id===active}">${esc(t.title)}</button>`).join('');
 $('#phaseTrip').innerHTML=options();$('#phaseTrip').value=trip;
 $('#phaseTitle').textContent=data.templates.find(t=>t.id===active)?.title||'Checklist';$('#phaseDescription').textContent=data.templates.find(t=>t.id===active)?.description||'';
 const progress=$('#phaseProgress'),key=active+'|'+trip,priorKey=progress.dataset.key;
 const previous=Number(progress.dataset.percent||0),count=its.filter(x=>done.has(x.id)).length;
 if(!progress.querySelector('.phase-progress>span'))progress.innerHTML='<div class="phase-progress-label"><span class="mcf-count"></span><span class="mcf-percent">0%</span></div><div class="phase-progress"><span></span></div>';
 progress.querySelector('.mcf-count').textContent=`${count} of ${its.length} completed`;
 let remainingLabel=progress.querySelector('.smart-remaining');if(!remainingLabel){remainingLabel=document.createElement('div');remainingLabel.className='smart-remaining';progress.append(remainingLabel)}remainingLabel.textContent=count===its.length&&its.length?'All tasks completed':`${its.length-count} tasks remaining`;
 const bar=progress.querySelector('.phase-progress>span'),label=progress.querySelector('.mcf-percent');
 const start=priorKey===key?previous:percent,reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
 if(progress._frame)cancelAnimationFrame(progress._frame);
 if(progress._innerFrame)cancelAnimationFrame(progress._innerFrame);
 if(progress._counter)cancelAnimationFrame(progress._counter);
 bar.style.transition=reduced?'none':'width 450ms cubic-bezier(.22,1,.36,1)';
 bar.style.width=start+'%';label.textContent=Math.round(start)+'%';
 progress.dataset.key=key;progress.dataset.percent=String(percent);
 if(reduced||start===percent){bar.style.width=percent+'%';label.textContent=percent+'%';}
 else{
  progress._frame=requestAnimationFrame(()=>{progress._innerFrame=requestAnimationFrame(()=>bar.style.width=percent+'%')});
  const begin=performance.now();const tick=now=>{const t=Math.min(1,(now-begin)/450),ease=1-(1-t)**3;label.textContent=Math.round(start+(percent-start)*ease)+'%';if(t<1)progress._counter=requestAnimationFrame(tick)};
  progress._counter=requestAnimationFrame(tick);
 }
 $('#phaseItems').classList.toggle('phase-editmode',edit);
 // iOS Safari does not support dependable native HTML drag/drop.
 // Reordering on touch devices is handled by pointer events on the grip.

 $('#phaseItems').innerHTML=its.map((x,i)=>`<div class="phase-task ${done.has(x.id)?'checked':''}" data-id="${esc(x.id)}" draggable="${edit && !matchMedia('(pointer:coarse)').matches}">${edit?'<span class="phase-drag" title="Drag to reorder">⠿</span>':''}<input type="checkbox" data-check="${esc(x.id)}" ${done.has(x.id)?'checked':''} ${edit?'disabled':''} aria-label="Complete ${esc(x.title)}"><div class="phase-task-main"><div class="phase-task-title">${esc(x.title)}</div>${x.guidance?`<small>${esc(x.guidance)}</small>`:''}</div>${edit?`<div class="phase-task-actions"><button class="secondary" data-up="${esc(x.id)}" ${i===0?'disabled':''} title="Move up">↑</button><button class="secondary" data-down="${esc(x.id)}" ${i===its.length-1?'disabled':''} title="Move down">↓</button><button class="secondary" data-edit="${esc(x.id)}">Edit</button><button class="secondary danger" data-delete="${esc(x.id)}">Delete</button></div>`:''}</div>`).join('')||'<div class="phase-empty">No tasks yet. Add your first task.</div>';
 $('#phaseAdd').hidden=$('#phaseAddToggle').getAttribute('aria-expanded')!=='true';$('#phaseAddToggle').hidden=false;$('#phaseEdit').textContent=edit?'Done':'Edit';$('#phaseReset').textContent='Reset';$('#phaseReset').disabled=!run||!done.size;
}
async function refresh(){data=await req('checklists?trip_id='+encodeURIComponent(trip));run=getRun();draw();}
async function ensureRun(){if(run)return run;const v=await req('checklists','POST',{action:'run',template_id:active,trip_id:trip});await refresh();return run||{id:v.id};}
async function updateOrder(ids){await req('checklists','PUT',{action:'reorder',template_id:active,ids});await refresh();}
/* PROFILE_PATCH_20261122 */
function profileField(key,label,type){
 const val=dimensionKeys.has(key)?metresFromMm(profile[key]):(profile[key]??'');
 if(key==='warranty_notes')return `<label class="wide"><span>${esc(label)}</span><textarea name="${key}" rows="3">${esc(val)}</textarea></label>`;
 if(key==='axles')return `<label><span>Axle configuration</span><select name="axles"><option value="">Select axle type</option><option value="1" ${String(val)==='1'?'selected':''}>Single axle</option><option value="2" ${String(val)==='2'?'selected':''}>Twin axle</option></select></label>`;
 if(key==='noseweight_limit_kg')return `<label><span>${esc(label)}</span><input name="${key}" type="number" min="0" step="any" value="${esc(val)}"><span class="profile-nose-guide"><strong data-nose-guide></strong><small>85% planning reference only — not a required loading target. Follow manufacturer limits.</small></span></label>`;
 if(key==='tyre_size'){
  const match=String(val).trim().match(/^(\d{3})\s*\/\s*(\d{2,3})\s*R\s*(\d{2})(?:\s+(\d{2,3})([A-Za-z]))?$/i);
  const parts=match?[match[1],match[2],match[3],match[4]||'',match[5]||'']:['','','','',''];
  const names=['Width (mm)','Profile (%)','Rim (inches)','Load index','Speed rating'];
  const ids=['width','profile','rim','load','speed'];
  const controls=ids.map((id,i)=>`<label class="tyre-segment"><span>${names[i]}</span><input data-tyre-part="${id}" type="text" inputmode="${id==='speed'?'text':'numeric'}" autocomplete="off" maxlength="${id==='width'||id==='profile'||id==='load'?3:id==='rim'?2:1}" placeholder="${['185','80','14','104','N'][i]}" value="${esc(parts[i])}"></label>`).join('');
  return `<div class="tyre-field wide"><span class="tyre-field-title">Tyre size</span><div class="tyre-segments">${controls}</div><input type="hidden" name="tyre_size" value="${esc(val)}"><div class="tyre-preview" data-tyre-preview aria-live="polite"></div><small class="profile-field-help">Enter the specification printed on your tyre sidewall. Load index and speed rating are optional.</small></div>`;
 }
 if(key==='insurance_contact'||key==='breakdown_contact')return `<label><span>${esc(label)}</span><input name="${key}" type="tel" value="${esc(val)}"><span class="profile-call-container" data-call="${key}"></span></label>`;
 return `<label><span>${esc(label)}</span><input name="${key}" type="${type||'text'}" ${type==='number'?'min="0" step="any"':''} value="${esc(val)}"></label>`;
}
function updateTyreSize(root){
 const hidden=root.querySelector('input[name="tyre_size"]');
 if(!hidden)return;
 const parts=[...root.querySelectorAll('[data-tyre-part]')];
 if(parts.length!==5)return;
 const [width,profile,rim,load,speed]=parts.map(x=>x.value.trim().toUpperCase());
 const any=parts.some(x=>x.value.trim());
 const core=width&&profile&&rim?`${width}/${profile} R${rim}`:'';
 const suffix=load&&speed?` ${load}${speed}`:'';
 const output=core+suffix;
 const valid=!any||(/^\d{3}$/.test(width)&&/^\d{2,3}$/.test(profile)&&/^\d{2}$/.test(rim)&&(!load&&!speed||/^\d{2,3}$/.test(load)&&/^[A-Z]$/.test(speed)));
 // Preserve any old unrecognised tyre size until the user edits structured fields.
 if(root.dataset.tyreChanged==='true')hidden.value=any?output:'';
 const preview=root.querySelector('[data-tyre-preview]');
 if(preview){preview.textContent=valid?(output?'Tyre specification: '+output:'Enter tyre dimensions above'):'Complete width, profile and rim; supply both load index and speed rating if used.';preview.classList.toggle('tyre-invalid',!valid)}
 hidden.setCustomValidity(valid?'':'Enter a valid tyre specification, e.g. 185/80 R14 104N');
}
function updateProfileExtras(){
 const root=$('#phaseProfileForm');if(!root)return;
 const nose=root.querySelector('[name="noseweight_limit_kg"]'),guide=root.querySelector('[data-nose-guide]');
 if(nose&&guide){const n=Number(nose.value);guide.textContent=nose.value.trim()!==''&&Number.isFinite(n)&&n>0?`85% reference: ${(n*.85).toLocaleString('en-GB',{maximumFractionDigits:1})} kg`:'Enter noseweight limit';}
 for(const key of ['insurance_contact','breakdown_contact']){const inp=root.querySelector(`[name="${key}"]`),slot=root.querySelector(`[data-call="${key}"]`);if(!inp||!slot)continue;const number=inp.value.trim(),dial=number.replace(/[^+0-9]/g,'');slot.replaceChildren();if(/^\+?[0-9]{6,15}$/.test(dial)){const a=document.createElement('a');a.href='tel:'+dial;a.className='profile-call-link';a.textContent='☎ Call '+number;slot.append(a);}}
}
function renderProfile(){
 const root=$('#phaseProfileForm');root.dataset.tyreChanged='false';
 const descriptions={
  'Identity':['🚐','Your caravan','The key details identifying your caravan.'],
  'Dimensions & weights':['⚖️','Dimensions & weights','Important for towing, campsite access and payload calculations.'],
  'Running gear':['🛞','Wheels & running gear','Tyres, axles and torque information for safety checks.'],
  'Onboard equipment':['🔌','Onboard equipment','Keep a reference of the systems fitted to your caravan.'],
  'Insurance':['🛡️','Caravan insurance','Policy and renewal details.'],'Breakdown cover':['🚨','Breakdown cover','Assistance and renewal details.'],'Ownership':['📄','Ownership & warranty','Purchase details and warranty information.']
 };
 root.innerHTML=fieldDefs.map(([section,fields],i)=>{
  const [icon,title,description]=descriptions[section]||['📋',section,'Caravan details'];
  return `<section class="ux-profile-group" aria-labelledby="ux-profile-heading-${i}"><div class="ux-profile-group-head"><span class="ux-profile-icon" aria-hidden="true">${icon}</span><div><h3 id="ux-profile-heading-${i}">${esc(title)}</h3><p>${esc(description)}</p></div></div><div class="ux-profile-fields">${fields.map(([key,label,type])=>profileField(key,label,type)).join('')}</div></section>`;
 }).join('');
 updateProfileExtras();
 updateTyreSize(root);
}
function setup(){if(!document.getElementById('tyre-segment-style')){const style=document.createElement('style');style.id='tyre-segment-style';style.textContent='#phaseProfileForm .tyre-field{display:block;min-width:0}#phaseProfileForm .tyre-field-title{display:block;font-weight:600;margin-bottom:9px}#phaseProfileForm .tyre-segments{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}#phaseProfileForm .tyre-segment{display:flex;flex-direction:column;gap:5px;min-width:0}#phaseProfileForm .tyre-segment span{font-size:12px;font-weight:600}#phaseProfileForm .tyre-segment input{width:100%;min-width:0;box-sizing:border-box}#phaseProfileForm .tyre-preview{margin-top:10px;padding:9px 12px;border-radius:8px;background:#eff4f8;font-weight:600}#phaseProfileForm .tyre-preview.tyre-invalid{color:#a21d27;background:#fff1f1}@media(max-width:480px){#phaseProfileForm .tyre-segments{grid-template-columns:repeat(2,minmax(0,1fr))}}';document.head.append(style)}const nav=$('.main-nav'),main=$('main');if(!nav||!main)return;
 const navButton=document.createElement('button');navButton.type='button';navButton.className='nav-button';navButton.dataset.page='checklists';navButton.textContent='☑ Checklists & Profile';nav.append(navButton);
 const page=document.createElement('section');page.id='checklistsPage';page.className='subpage';page.hidden=true;page.innerHTML=`<div class="phase-head"><div><h2>Caravan companion</h2><p>Reusable safety checklists and your caravan specifications.</p></div></div><div class="phase-tabs"><button class="active" data-section="lists">☑ Checklists</button><button data-section="profile">🚐 Caravan profile</button></div><div id="phaseError" class="phase-error" role="alert"></div><div id="phaseLists"><div class="phase-card"><div class="phase-head"><div><h3 class="phase-checklist-title">Your checklists</h3><p class="phase-muted">Tick as you go, customise the order and reset for your next journey.</p></div><label class="phase-trip">Trip (optional)<select id="phaseTrip"></select></label></div><div class="phase-tabs" id="phaseTabs"></div><div class="phase-checklist-topline"><h3 id="phaseTitle"></h3><button type="button" id="phaseSafetyInfo" class="phase-safety-info" aria-label="Read checklist safety reminder" title="Safety information">ⓘ</button></div><p class="phase-subtitle" id="phaseDescription"></p><div id="phaseProgress"></div><dialog id="phaseSafetyDialog" class="phase-safety-dialog"><h3>Safety reminder</h3><p>These checklists are prompts, not certification of roadworthiness. Always follow the specific caravan, coupling and tow vehicle manufacturers' instructions.</p><button type="button" id="phaseSafetyClose">Got it</button></dialog><div class="phase-toolbar"><button type="button" id="phaseAddToggle" class="secondary phase-add-toggle" hidden aria-expanded="false" aria-controls="phaseAdd">+ Add task</button><form id="phaseAdd" class="phase-add" hidden><label>New task<input name="title" required maxlength="200" placeholder="e.g. Secure bike rack"></label><label>Optional guidance<input name="guidance" maxlength="1000" placeholder="Extra instructions"></label><button>Add task</button></form><div class="phase-actions"><button type="button" id="phaseEdit" class="secondary">Edit</button><button type="button" id="phaseReset" class="secondary">Reset</button></div></div><div id="phaseItems" class="phase-list"></div></div></div><div id="phaseProfile" hidden><div class="phase-card"><div class="ux-profile-intro"><span class="ux-profile-eyebrow">MY CARAVAN</span><h3>Caravan specifications</h3><p>Keep your caravan details in one place. Fields are optional; confirm technical figures against the handbook or weight plate.</p></div><form id="phaseProfileSave"><div class="phase-form" id="phaseProfileForm"></div><div class="phase-actions"><button type="submit">Save caravan details</button></div></form></div></div>`;
 const target=$('#maintenancePage')||$('#towingPage');target.insertAdjacentElement('afterend',page);
 // Capture phase tab only; allow the existing app's navigation to handle its own pages.
 window.addEventListener('planner:navigate',e=>{if(['profile','checklists'].includes(e.detail.page))load();});
 page.querySelectorAll('[data-section]').forEach(b=>b.onclick=()=>{page.querySelectorAll('[data-section]').forEach(x=>x.classList.toggle('active',x===b));$('#phaseLists').hidden=b.dataset.section!=='lists';$('#phaseProfile').hidden=b.dataset.section!=='profile';});
 $('#phaseTrip').onchange=async e=>{trip=e.target.value;await refresh().catch(alertError)};
 $('#phaseTabs').onclick=e=>{const b=e.target.closest('[data-template]');if(!b)return;active=b.dataset.template;edit=false;run=getRun();draw();};
 $('#phaseEdit').onclick=()=>{edit=!edit;$('#phaseAddToggle').setAttribute('aria-expanded','false');draw()};
 $('#phaseAddToggle').onclick=()=>{const expanded=$('#phaseAddToggle').getAttribute('aria-expanded')==='true';$('#phaseAddToggle').setAttribute('aria-expanded',String(!expanded));$('#phaseAdd').hidden=expanded;if(!expanded)$('#phaseAdd input[name=title]')?.focus()};
 $('#phaseSafetyInfo').onclick=()=>$('#phaseSafetyDialog').showModal();
 $('#phaseSafetyClose').onclick=()=>$('#phaseSafetyDialog').close();
 $('#phaseAdd').onsubmit=async e=>{e.preventDefault();const v=Object.fromEntries(new FormData(e.target));try{await req('checklists','POST',{action:'item',template_id:active,...v});e.target.reset();$('#phaseAddToggle').setAttribute('aria-expanded','false');await refresh()}catch(err){alertError(err)}};
 $('#phaseReset').onclick=async()=>{if(!confirm('Start a fresh checklist? Your task list and previous completion history will be kept.'))return;try{await req('checklists','POST',{action:'run',template_id:active,trip_id:trip});await refresh()}catch(err){alertError(err)}};
 $('#phaseItems').onchange=async e=>{const id=e.target.dataset.check;if(!id)return;const previous=e.target.checked;try{const r=await ensureRun();await req('checklists','PUT',{action:'check',run_id:r.id,item_id:id,checked:previous});await refresh()}catch(err){e.target.checked=!previous;alertError(err)}};
 $('#phaseItems').onclick=async e=>{const b=e.target.closest('button');if(!b)return;const id=b.dataset.up||b.dataset.down||b.dataset.edit||b.dataset.delete,its=items(),i=its.findIndex(x=>x.id===id),item=its[i];if(!item)return;try{if(b.dataset.up||b.dataset.down){const j=i+(b.dataset.up?-1:1);if(j<0||j>=its.length)return;[its[i],its[j]]=[its[j],its[i]];await updateOrder(its.map(x=>x.id));}else if(b.dataset.edit){const title=prompt('Task name:',item.title);if(title===null)return;const guidance=prompt('Guidance (optional):',item.guidance||'');if(guidance===null)return;await req('checklists','PUT',{action:'item',id,title,guidance});await refresh();}else if(b.dataset.delete&&confirm('Delete this task from the checklist?')){await req('checklists','DELETE',{action:'item',id});await refresh();}}catch(err){alertError(err)}};
 let dragging=null;$('#phaseItems').addEventListener('dragstart',e=>{const row=e.target.closest('[data-id]');if(!edit||!row)return;dragging=row.dataset.id;row.classList.add('dragging');});$('#phaseItems').addEventListener('dragover',e=>{if(edit&&dragging)e.preventDefault()});$('#phaseItems').addEventListener('drop',async e=>{e.preventDefault();const target=e.target.closest('[data-id]');if(!target||!dragging||dragging===target.dataset.id)return;const ids=items().map(x=>x.id),from=ids.indexOf(dragging),to=ids.indexOf(target.dataset.id);ids.splice(from,1);ids.splice(to,0,dragging);dragging=null;try{await updateOrder(ids)}catch(err){alertError(err)}});$('#phaseItems').addEventListener('dragend',()=>{dragging=null;$('#phaseItems').querySelectorAll('.dragging').forEach(x=>x.classList.remove('dragging'))});
 // Mobile pointer-based drag handle requests the same persisted reorder API as arrow buttons.
 $('#phaseItems').addEventListener('mce-reorder',async e=>{
  const {fromId,toId}=e.detail||{};
  const ids=items().map(x=>String(x.id));
  const from=ids.indexOf(String(fromId)),to=ids.indexOf(String(toId));
  if(!edit||from<0||to<0||from===to)return;
  const [moved]=ids.splice(from,1);ids.splice(to,0,moved);
  try{await updateOrder(ids)}catch(err){alertError(err)}
 });
 $('#phaseProfileForm').addEventListener('input',e=>{if(e.target.matches('[data-tyre-part]')){e.currentTarget.dataset.tyreChanged='true';updateTyreSize(e.currentTarget);}if(['noseweight_limit_kg','insurance_contact','breakdown_contact'].includes(e.target.name))updateProfileExtras()});
 $('#phaseProfileSave').onsubmit=async e=>{e.preventDefault();updateTyreSize($('#phaseProfileForm'));const tyre=$('#phaseProfileForm input[name=tyre_size]');if(tyre&&!tyre.checkValidity()){tyre.closest('.tyre-field')?.querySelector('[data-tyre-part]')?.focus();return;}try{const values=Object.fromEntries(new FormData(e.target));for(const key of dimensionKeys){if(Object.hasOwn(values,key))values[key]=mmFromMetres(values[key]);}profile=await req('caravan-profile','PUT',values);renderProfile();$('#phaseError').textContent='';window.caravanUXToast?.('Caravan profile saved')}catch(err){alertError(err)}};
 async function load(){try{if(!loaded){[trips,profile]=await Promise.all([req('trips'),req('caravan-profile')]);renderProfile();loaded=true;}await refresh();$('#phaseError').textContent='';}catch(err){alertError(err)}}
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',setup,{once:true});else setup();
})();
