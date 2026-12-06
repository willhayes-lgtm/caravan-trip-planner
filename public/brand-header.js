(()=>{'use strict';
const name='My Caravan Planner';
async function request(method='GET',data){const r=await fetch('/api/household-settings',{method,cache:'no-store',headers:{'Content-Type':'application/json'},body:data?JSON.stringify(data):undefined});const j=await r.json();if(!r.ok)throw Error(j.error||'Unable to save settings');return j;}
function init(){const brand=document.querySelector('body>header>.planner-brand');if(!brand)return;const household=brand.querySelector('.planner-household');const title=brand.querySelector('h1');const icon=window.PlannerIcons?.create('caravan');if(icon)title.prepend(icon);document.title=name;const side=document.querySelector('.ux-brand strong');if(side)side.textContent=name;
const panel=document.querySelector('#settingsDataDialog .settings-modal-body');let form,input,status,save;
if(panel&&!document.getElementById('plannerHouseholdForm')){form=document.createElement('form');form.id='plannerHouseholdForm';form.innerHTML='<strong>Personalisation</strong><label>Household name<input name="household" maxlength="80" autocomplete="off" placeholder="Your family name (optional)"></label><button type="submit" disabled>Save household name</button><small role="status" aria-live="polite">Loading settings…</small>';panel.prepend(form);input=form.elements.household;status=form.querySelector('[role=status]');save=form.querySelector('button');}
function apply(value){household.textContent=value;household.hidden=!value;if(input)input.value=value;}
request().then(j=>{apply(j.household_name);if(save){save.disabled=false;status.textContent='';}}).catch(()=>{if(status)status.textContent='Could not load household settings. Refresh to retry.';});
form?.addEventListener('submit',async e=>{e.preventDefault();save.disabled=true;status.textContent='Saving…';try{const j=await request('PUT',{household_name:input.value});apply(j.household_name);status.textContent='Saved across devices.';}catch(err){status.textContent=err.message;}finally{save.disabled=false;}});
// Reuse an existing campsite photograph, avoiding a new external image dependency.
fetch('/api/trips',{cache:'no-store'}).then(r=>{if(!r.ok)throw Error();return r.json()}).then(j=>{const trips=Array.isArray(j)?j:j.trips||[];const t=trips.find(t=>/beechwood grange/i.test(t.title)&&t.image_url)||trips.find(t=>t.image_url&&/campsite|holiday park|touring park/i.test(t.title));if(!t)return;const u=new URL(t.image_url,location.origin);if(!['https:','http:'].includes(u.protocol))return;document.querySelector('body>header').style.setProperty('--planner-header-photo',`url(${JSON.stringify(u.href)})`);}).catch(()=>{});
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
