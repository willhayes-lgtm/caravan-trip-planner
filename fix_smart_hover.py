from pathlib import Path
p=Path('public/smart-refinement.css')
s=p.read_text()
marker='/* Smart zone contrast fix */'
css='\n'+marker+'\n'
for cls,bg,fg in [('', '#e5ecee','#123f52'),('.teal','#d9efeb','#17695f'),('.amber','#ffedcb','#80500b'),('.red','#f9dada','#a3232d')]:
 css+=f'html body .smart-v2 .smart-caravan button.smart-zone{cls} {{background:{bg}!important;color:{fg}!important;}}\n'
css+='html body .smart-v2 .smart-caravan button.smart-zone:hover {box-shadow:inset 0 0 0 2px currentColor!important;}\nhtml body .smart-v2 .smart-caravan button.smart-zone:focus-visible,html body .smart-v2 .smart-caravan button.smart-zone[aria-pressed="true"] {outline:3px solid currentColor!important;outline-offset:-4px!important;}\nhtml body .smart-v2 .smart-caravan button.smart-zone :is(span,strong,small){color:inherit!important;}\n'
if marker not in s:p.write_text(s+css)
print('Zone contrast updated')
