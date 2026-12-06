from pathlib import Path
import re
root=Path(__file__).resolve().parent/'public'
h=root/'index.html'; j=root/'app.js'
a=h.read_text(); b=j.read_text()
if 'filter-cleanup.css' not in a:
    old='<label class="past-filter"><input type="checkbox" id="showPastTrips"> Show past trips</label>'
    assert old in a, 'Unexpected filter markup; no changes written'
    a=a.replace(old,'').replace('Upcoming trip status','Trip status').replace('Clear filters','Reset filters').replace('One-way from Lymm Marina ','')
    a=re.sub(r'<p class="footnote">Distances are manually entered one-way road-mile estimates from Lymm Marina, not live route calculations\. Images are supplied by you\. Data is stored in Cloudflare D1\.</p>','',a)
    a=a.replace('</head>','<link rel="stylesheet" href="/filter-cleanup.css?v=1">\n</head>',1)
    old="const showPast=$('#showPastTrips').checked,order=$('#sortTrips').value,today=todayISO();"
    assert old in b
    b=b.replace(old,"const order=$('#sortTrips').value,today=todayISO();")
    old='return isPast?showPast:selectedStatuses.has(t.status);'
    assert old in b
    b=b.replace(old,"return selectedStatuses.has(t.status==='cancelled'?'cancelled':isPast?'completed':t.status);")
    b=b.replace('// The past-trip toggle shows historical holidays independently of the upcoming status choices.','// Historical non-cancelled trips belong to the Completed filter.')
    b=b.replace("$('#showPastTrips').onchange=render;",'').replace("$('#showPastTrips').checked=false;",'')
    assert 'showPastTrips' not in b
    a=re.sub(r'(/app\.js\?v=)[^" ]+',r'\g<1>filter-cleanup-1',a)
    j.write_text(b); h.write_text(a)
    print('Filter cleanup installed.')
else: print('Already installed.')
