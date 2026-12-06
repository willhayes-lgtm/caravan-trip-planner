from pathlib import Path
import subprocess, tempfile, re
p=Path('public/app.js'); c=Path('public/trip-cards-v2.css'); h=Path('public/index.html')
s=p.read_text(); css=c.read_text(); html=h.read_text()
old='''<details class="tc-more"><summary aria-label="More trip actions">${ico('more')} More</summary><button class="secondary" data-delete="${safe(t.id)}">Delete trip</button></details>'''
new='''<button type="button" class="secondary tc-delete" data-delete="${safe(t.id)}" aria-label="Delete trip" title="Delete trip"><svg class="tc-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M3 6h18M9 6V3h6v3M5 6l1 15h12l1-15M10 10v7m4-7v7"/></svg></button>'''
assert '/* trip cards v2 */' in s, 'Install trip cards v2 first'
if old in s:
    assert s.count(old)==1, 'Unexpected duplicate renderer'
    s=s.replace(old,new,1)
else:
    assert new in s, 'Trip action markup differs; no files changed'
assert 'data-delete' in s and 'confirm(' in s, 'Check existing deletion handler'
marker='/* trip direct delete v1 */'
if marker not in css:
    css+='\n'+marker+'''\n#trips .tc-v2 .tc-actions{align-items:stretch}#trips .tc-v2 .tc-actions>button.tc-delete{flex:0 0 48px!important;width:48px!important;min-width:48px;min-height:44px;display:inline-flex!important;align-items:center;justify-content:center;padding:0!important;background:#fbeeee!important;color:#a52e35!important;border:1px solid #f1d4d6;border-radius:10px}#trips .tc-v2 .tc-actions>button.tc-delete:hover{background:#f5dce0!important;color:#92232b!important}#trips .tc-v2 .tc-actions>button.tc-delete:focus-visible{outline:2px solid #a52e35;outline-offset:2px}#trips .tc-v2 .tc-actions>button.tc-delete .tc-icon{width:20px;height:20px;display:block}\n'''
html,n=re.subn(r'trip-cards-v2\.css(?:\?v=[^"\s]*)?', 'trip-cards-v2.css?v=2-delete',html)
assert n==1, 'Expected one trip stylesheet reference'
with tempfile.TemporaryDirectory() as d:
    q=Path(d)/'app.js'; q.write_text(s); subprocess.run(['node','--check',str(q)],check=True)
p.write_text(s); c.write_text(css); h.write_text(html)
print('Direct trip delete installed; JavaScript syntax passed.')
