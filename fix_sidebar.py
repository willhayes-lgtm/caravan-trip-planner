from pathlib import Path
import re
p=Path('public/planner-icons.css'); h=Path('public/index.html')
s=p.read_text(); html=h.read_text()
marker='/* independent sidebar v3 */'
css='''/* independent sidebar v3 */
html body .ux-sidebar .ux-nav :is(a,button,.nav-button),html body .ux-sidebar .ux-account-footer :is(a,button,summary){display:flex!important;justify-content:flex-start!important;align-items:center!important;text-align:left!important;gap:10px!important;box-sizing:border-box;width:100%;padding-inline:12px!important}
html body .ux-sidebar .planner-icon{flex:0 0 20px;width:20px;height:20px}
html body .ux-sidebar .ux-brand-icon .planner-icon{width:30px;height:30px}
html body .ux-sidebar{box-sizing:border-box;overflow-y:auto!important;overflow-x:hidden;overscroll-behavior-y:contain;-webkit-overflow-scrolling:touch;min-height:0!important;align-self:start}
html body .ux-sidebar .ux-nav,html body .ux-sidebar .ux-account-footer{flex-shrink:0!important}
@media(min-width:901px){html body .ux-sidebar{position:sticky!important;top:0!important;height:100vh!important;height:100dvh!important;max-height:100dvh!important}html body .ux-menu-toggle,html body>header>.ux-menu-toggle{display:none!important}html body>header{justify-content:flex-start!important}html body>header>div:first-of-type{margin-inline:0!important;text-align:left!important}}
@media(max-width:900px){html body.ux-menu-open{overflow:hidden!important;overscroll-behavior:none}html body .ux-sidebar{position:fixed!important;top:0!important;bottom:auto!important;height:100vh!important;height:100dvh!important;max-height:100dvh!important;touch-action:pan-y;overflow-y:auto!important}html body.ux-menu-open .ux-sidebar{transform:translateX(0)!important}html body>header{justify-content:flex-start!important}html body>header>.ux-menu-toggle{order:0!important;margin:0!important}html body>header>div:first-of-type{order:1!important;min-width:0!important;text-align:left!important}}
html body .ux-backdrop:not(.unused){padding:0!important}
html body:not(.ux-menu-open) .ux-backdrop{display:none!important}
'''
# Remove prior broad alignment rule, which can override navigation selectors.
s=s.replace('justify-content:center;gap:7px','gap:7px')
s=s.split(marker)[0].rstrip()+'\n\n'+css
html,n=re.subn(r'(/planner-icons\.css)(?:\?[^"\']*)?(?=["\'])',r'\1?v=20261206-sidebar-v3',html)
if not n: raise SystemExit('No planner-icons.css reference; no changes made')
p.write_text(s);h.write_text(html);print('Sidebar fix installed')
