from pathlib import Path
import re, subprocess
p=Path('public/index.html'); js=p.parent/'caravan-drag.js'
subprocess.run(['node','--check',str(js)],check=True)
s=p.read_text(); pattern=r'(<script\b[^>]*src=["\']/?caravan-drag\.js)(?:\?[^"\']*)?(["\'])'
s,n=re.subn(pattern,r'\g<1>?v=20261206-touch2\2',s,flags=re.I)
if n!=1: raise SystemExit('Expected exactly one existing caravan-drag.js reference; no HTML changes made.')
p.write_text(s); print('Mobile drag fix installed')
