(()=>{'use strict';
function init(){
 const page=document.getElementById('tripsPage'), head=page?.querySelector(':scope > .toolbar'), details=page?.querySelector(':scope > .filters-disclosure');
 const add=document.getElementById('add');if(!head||!details||!add)return;
 const actions=add.parentElement; if(!actions)return;
 head.classList.add('trip-toolbar-v3');actions.classList.add('trip-toolbar-actions');
 const toggle=document.createElement('button');toggle.type='button';toggle.className='secondary trip-filter-toggle';toggle.setAttribute('aria-controls','trip-filter-options');details.id='trip-filter-options';
 toggle.innerHTML='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"/></svg><span>Filter</span><span class="trip-filter-count"></span>';
 actions.prepend(toggle);details.classList.add('trip-toolbar-filter');
 function update(){toggle.setAttribute('aria-expanded',String(details.open));const count=[...details.querySelectorAll('[name=tripStatusFilter]')].filter(x=>x.checked!==['booked','planned'].includes(x.value)).length+Number(!!details.querySelector('#showPastTrips')?.checked)+Number((details.querySelector('#sortTrips')?.value||'date')!=='date');toggle.querySelector('.trip-filter-count').textContent=count?String(count):'';}
 toggle.addEventListener('click',()=>{details.open=!details.open;update()});details.addEventListener('toggle',update);details.addEventListener('change',update);details.addEventListener('click',()=>setTimeout(update,0));update();
 // Keep the original dashboard control and its handlers; existing navigation controllers own its placement.
 function sync(){const bar=document.getElementById('uxPinCurrent')?.closest('.ux-page-pinbar');if(!bar||document.body.dataset.currentPage!=='trips'||!page.contains(bar))return;head.classList.add('trip-toolbar-v3');}
 window.addEventListener('planner:navigate',sync);sync();
}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
