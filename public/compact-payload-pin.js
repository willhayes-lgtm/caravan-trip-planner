(()=>{
'use strict';
const $=(s,r=document)=>r.querySelector(s), mobile=matchMedia('(max-width:900px)');
const pages={trips:'tripsPage',wishlist:'wishlistPage',shopping:'shoppingPage',towing:'towingPage',service:'servicePage',payload:'payloadPage',maintenance:'maintenancePage',checklists:'checklistsPage',profile:'checklistsPage'};
const grid='<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>';
let queued=false, compact;
function sync(){queued=false;
 const pin=$('#uxPinCurrent'), key=document.body.dataset.currentPage;
 if(pin){const on=pin.getAttribute('aria-pressed')==='true', label=on?'Remove from dashboard':'Add to dashboard';
 if(!$('.universal-pin',pin)||pin.dataset.universalState!==label){pin.dataset.universalState=label;pin.innerHTML=`<span class="universal-pin">${grid}<span aria-hidden="true">${on?'✓':'+'}</span><span class="universal-pin-label">${on?'Added to dashboard':'Add to dashboard'}</span></span>`;}
 pin.title=label;pin.setAttribute('aria-label',label);
 const bar=pin.closest('.ux-page-pinbar'), page=document.getElementById(pages[key]||'');
 const heading=page?.querySelector(key==='payload'?'#payloadTab .section-head':key==='service'?'#serviceTab .section-head':':scope > .toolbar, :scope > .phase-head, :scope > .section-head');
 const target=key==='trips'?(page?.querySelector('.trip-toolbar-actions')||heading):heading;
 if(bar&&target&&!pin.hidden){if(bar.parentElement!==target)target.append(bar);target.classList.add('universal-action-heading');bar.classList.add('universal-pinbar');}
 }
 const root=$('#payloadSummary'), hero=root&&$('.release-payload',root), header=$('body > header');
 if(!compact){compact=document.createElement('div');compact.className='compact-payload-float';compact.hidden=true;compact.innerHTML='<div class="compact-payload-line"><div><small>Remaining payload</small><strong></strong></div><div class="compact-payload-used"></div></div><div class="compact-payload-track"><div></div></div>';document.body.append(compact);}
 const top=Math.max(0,header?.getBoundingClientRect().bottom||0);
 const visible=mobile.matches&&hero&&root.getClientRects().length&&(!key||key==='payload')&&hero.getBoundingClientRect().bottom<=top;
 compact.hidden=!visible;if(!visible)return;
 compact.style.top=top+'px';compact.dataset.level=hero.dataset.level||'neutral';
 const value=$('.payload-remaining strong',hero)?.textContent||'—';const usage=($('.payload-usage-label',hero)?.textContent||'').replace(/(used)\s*(?=\d)/i,'$1 ');
 const nums=[...usage.matchAll(/[\d,.]+/g)].map(x=>Number(x[0].replace(/,/g,'')));
 const set=(el,v)=>{if(el.textContent!==v)el.textContent=v};set($('strong',compact),value);set($('.compact-payload-used',compact),usage);
 $('.compact-payload-track div',compact).style.width=(nums.length>=2&&nums[1]>0?Math.max(0,Math.min(100,100*nums[0]/nums[1])):0)+'%';
 const rect=root.getBoundingClientRect();compact.style.left=Math.max(8,rect.left)+'px';compact.style.width=Math.min(rect.width,innerWidth-16)+'px';
}
function schedule(){if(!queued){queued=true;requestAnimationFrame(sync)}}
new MutationObserver(schedule).observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['aria-pressed','hidden','data-current-page']});window.addEventListener('scroll',schedule,{passive:true,capture:true});window.addEventListener('resize',schedule);window.addEventListener('planner:navigate',schedule);schedule();
})();
