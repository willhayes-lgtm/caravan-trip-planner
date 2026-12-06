from pathlib import Path
p=Path('public/planner-icons.js'); c=Path('public/planner-icons.css')
s=p.read_text(); css=c.read_text()
s=s.replace(".ux-nav-link,.ux-menu-toggle", ".ux-nav a,.ux-nav button,.ux-nav-link,.ux-menu-toggle")
s=s.replace("let label=clean(el.textContent);apply(el,nav[label],label)","let label=clean(el.textContent);apply(el,nav[label]||nav[label.replace(/^Caravan /,'')],label)")
s=s.replace("el.matches('.smart-close')||/^Close\\b/i.test(a)","!el.matches('.ux-backdrop')&&(el.matches('.smart-close')||/^Close\\b/i.test(a))")
s=s.replace("document.querySelectorAll('button').forEach(el=>{", "document.querySelectorAll('button:not(.ux-nav button):not(.ux-backdrop)').forEach(el=>{")
s=s.replace("dashboard:'pin'", "dashboard:'dashboard'")
s=s.replace("el.classList.add('planner-icon-control');", "el.classList.add('planner-icon-control');")
# Keep dashboard shortcut pin semantics when explicitly labelled + Dashboard.
s=s.replace("dashboard:'dashboard'})[label.toLowerCase()]", "dashboard:/^\\s*\\+/.test(el.textContent)?'pin':'dashboard'})[label.toLowerCase()]")
# Replace the broad display override, which exposed hidden navigation controls.
css=css.replace('display:inline-flex!important;align-items:center!important;', 'align-items:center!important;')
css=css.replace('html body .ux-nav-link.planner-icon-control,html body .ux-account-footer .planner-icon-control', 'html body .ux-nav .planner-icon-control,html body .ux-account-footer .planner-icon-control')
marker='/* planner icon regression fix */'
if marker not in css: css+='\n'+marker+'''\nhtml body .ux-nav .planner-icon-control{display:flex!important;justify-content:flex-start!important;text-align:left!important;gap:10px!important}\nhtml body .ux-nav .planner-icon{width:20px;height:20px}\nhtml body button.planner-icon-control:not(.ux-menu-toggle):not(.ux-backdrop):not([hidden]){align-items:center}\nhtml body .planner-icon-control[hidden]{display:none!important}\nhtml body .ux-backdrop:not([hidden]){padding:0!important}\n@media(min-width:901px){html body .ux-menu-toggle{display:none!important}}\n@media(max-width:900px){html body>header>.ux-menu-toggle{display:inline-flex!important;align-items:center;justify-content:center;flex:0 0 auto!important;order:0!important;margin:0!important}html body>header>div:first-of-type{flex:1 1 auto!important;min-width:0!important;order:1!important}html body>header{justify-content:flex-start!important}}\n'''
# Only write after checking expected source.
if 'const paths=' not in s or '.planner-icon' not in css: raise SystemExit('Unexpected icon source; no changes made')
p.write_text(s);c.write_text(css)
i=Path('public/index.html'); import re
h=i.read_text();h=re.sub(r'(/planner-icons\.(?:js|css))(?:\?[^"\']*)?',r'\1?v=20261206-layout-fix',h);i.write_text(h)
print('Icon regression fix installed')
