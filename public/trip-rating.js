(()=>{
 const form=document.querySelector('#tripForm'), dialog=document.querySelector('#editor');
 if(!form||!dialog)return;
 const status=form.elements.namedItem('status'), select=form.elements.namedItem('rating'), field=document.querySelector('#ratingField');
 if(!status||!select||!field)return;
 const anchor=status.closest('label');
 const group=document.createElement('div'); group.className='trip-rating-control'; group.setAttribute('role','group'); group.setAttribute('aria-label','Rate your stay out of 10');
 const title=document.createElement('strong');title.textContent='Rate your stay (optional)';group.append(title);
 const row=document.createElement('div');row.className='trip-rating-options';group.append(row);
 const note=document.createElement('span');note.className='trip-rating-note';group.append(note);
 const buttons=[];
 for(let i=1;i<=10;i++){const b=document.createElement('button');b.type='button';b.textContent=i;b.setAttribute('aria-label',`${i} out of 10`);b.addEventListener('click',()=>{select.value=String(i);sync()});row.append(b);buttons.push(b)}
 const clear=document.createElement('button');clear.type='button';clear.className='trip-rating-clear';clear.textContent='Clear rating';clear.addEventListener('click',()=>{select.value='0';sync()});group.append(clear);
 function sync(){if(group.previousElementSibling!==anchor)anchor.after(group);group.hidden=status.value!=='completed'||anchor.hidden||getComputedStyle(anchor).display==='none';field.classList.add('trip-rating-original');const value=Number(select.value)||0;buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i+1===value)));note.textContent=value?`${value}/10 · Your rating`:'Not rated';clear.hidden=!value;}
 dialog.addEventListener('click',()=>requestAnimationFrame(sync));status.addEventListener('change',sync);select.addEventListener('change',sync);
 new MutationObserver(sync).observe(dialog,{attributes:true,attributeFilter:['open']});sync();
})();
