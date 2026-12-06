from pathlib import Path
import re
p=Path('public/app.js'); h=Path('public/index.html')
s=p.read_text(); html=h.read_text()
marker='/* shopping rows v1 */'
if marker not in s:
    pattern=r"(?m)^\s*\$\('#shoppingItems'\)\.innerHTML=shopping\.map\(x=>.*$"
    matches=list(re.finditer(pattern,s))
    if len(matches)!=1: raise SystemExit('Expected shopping renderer not found; no files changed.')
    replacement=r''' /* shopping rows v1 */
 const shopRoot=$('#shoppingItems');
 const oldOpen=shopRoot.querySelector('details')?.open||false;
 const sort=shopRoot.querySelector('select')?.value||'priority';
 const rank={high:0,medium:1,low:2};
 const sorted=[...shopping].sort((a,b)=>sort==='price'?Number(a.estimated_cost)-Number(b.estimated_cost):sort==='name'?String(a.name).localeCompare(String(b.name)):(rank[String(a.priority).toLowerCase()]??3)-(rank[String(b.priority).toLowerCase()]??3));
 const row=x=>`<article class="shop-row"><button type="button" class="shop-tick secondary" role="checkbox" aria-checked="${!!Number(x.purchased)}" aria-label="${Number(x.purchased)?'Mark unpurchased':'Mark purchased'}" data-list-toggle="${safe(x.id)}">${Number(x.purchased)?'✓':'○'}</button><div class="shop-copy"><h3>${safe(x.name)}</h3><span class="shop-priority" data-priority="${safe(String(x.priority).toLowerCase())}">${safe(x.priority)} priority</span>${x.url?` · <a href="${safe(x.url)}" target="_blank" rel="noopener noreferrer">Product link</a>`:''}${x.notes?`<p>${safe(x.notes)}</p>`:''}</div><strong class="shop-price">${money(x.estimated_cost)}</strong><div class="shop-actions"><button class="secondary" aria-label="Edit" title="Edit" data-list-edit="shopping" data-id="${safe(x.id)}">✎</button><button class="secondary" aria-label="Delete" title="Delete" data-list-delete="shopping" data-id="${safe(x.id)}">⌫</button></div></article>`;
 const pending=sorted.filter(x=>!Number(x.purchased)), bought=sorted.filter(x=>Number(x.purchased));
 shopRoot.innerHTML=`<div class="shop-sort"><label>Sort by <select aria-label="Sort shopping list"><option value="priority">Priority</option><option value="price">Price</option><option value="name">Name</option></select></label></div><div class="shop-rows">${pending.map(row).join('')||'<p>Nothing left to buy.</p>'}</div><details class="shop-purchased" ${oldOpen?'open':''}><summary>Purchased (${bought.length}) · ${money(bought.reduce((n,x)=>n+Number(x.estimated_cost||0),0))} estimated cost</summary><div class="shop-rows">${bought.map(row).join('')||'<p>No purchased items yet.</p>'}</div></details>`;
 const picker=shopRoot.querySelector('select');picker.value=sort;picker.onchange=()=>{const ordered=[...shopping].sort((a,b)=>picker.value==='price'?Number(a.estimated_cost)-Number(b.estimated_cost):picker.value==='name'?String(a.name).localeCompare(String(b.name)):(rank[String(a.priority).toLowerCase()]??3)-(rank[String(b.priority).toLowerCase()]??3));const groups=shopRoot.querySelectorAll('.shop-rows');groups[0].innerHTML=ordered.filter(x=>!Number(x.purchased)).map(row).join('')||'<p>Nothing left to buy.</p>';groups[1].innerHTML=ordered.filter(x=>Number(x.purchased)).map(row).join('')||'<p>No purchased items yet.</p>';};'''
    m=matches[0];s=s[:m.start()]+ '\n'+replacement+s[m.end():]
if 'shopping-rows.css' not in html:
    if '</head>' not in html: raise SystemExit('Missing head; no files changed.')
    html=html.replace('</head>','<link rel="stylesheet" href="shopping-rows.css?v=1"></head>',1)
# bump existing app reference
html=re.sub(r'(src=["\'](?:\./)?app\.js)(?:\?[^"\']*)?(["\'])',r'\1?v=shoppingrows1\2',html)
p.write_text(s);h.write_text(html)
print('Shopping rows installed')
