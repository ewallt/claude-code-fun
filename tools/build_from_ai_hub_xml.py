import sys, html, xml.etree.ElementTree as ET
src, out = sys.argv[1], sys.argv[2]
r = ET.parse(src).getroot()
e = lambda s: html.escape((s or '').strip())
srcs = {}
for s in r.iter('source'):
    srcs[s.get('id')] = s
secs = []
for i, p in enumerate(r.findall('perspective')):
    nodes = {n.get('id'): n for n in p.findall('node')}
    edges = [(x.get('from'), x.get('to')) for x in p.find('relationships')]
    order = [edges[0][0]] + [t for _, t in edges]
    parts = []
    shown_ext = False
    for k, nid in enumerate(order):
        n = nodes[nid]
        ext = n.get('attribution') == 'research-extension'
        if ext and not shown_ext:
            parts.append('<p class="ext">Research extension beyond Tonstad’s documented readings</p>')
            shown_ext = True
        cls = 'nd' + (' last' if k == len(order) - 1 else '') + (' dash' if ext else '')
        parts.append(f'<div class="{cls}"><p class="ref">{e(n.findtext("references"))}</p>'
                     f'<h3>{e(n.findtext("heading"))}</h3><p class="body">{e(n.findtext("explanation"))}</p></div>')
        if k < len(order) - 1:
            parts.append('<div class="ar" aria-hidden="true">↓</div>')
    note = p.find('note')
    links = ''.join(f'<li><a href="{e(s.get("url"))}">{e(s.text)}</a></li>' for s in p.find('sources'))
    secs.append(f'''<section id="{p.get('id')}" data-label="{e(p.get('label'))}">
<h2>{e(p.findtext('title'))}</h2><p class="psub">{e(p.findtext('subtitle'))}</p>
{''.join(parts)}
<div class="note"><h4>{e(note.get('heading'))}</h4><p>{e(note.text)}</p></div>
<div class="src"><p>Sources</p><ul>{links}</ul></div>
</section>''')
page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(r.findtext('title'))}</title>
<style>
body{{margin:0;background:#0B1A33;color:#F4F4EF;font:17px/1.55 Georgia,'Times New Roman',serif}}
.wrap{{max-width:680px;margin:0 auto;padding:28px 16px 48px}}
h1{{color:#F2EBD9;font-weight:500;font-size:28px;margin:0 0 4px;line-height:1.25}}
.sub{{color:#C7CEDB;font-size:15px;margin:0 0 6px}}
.scope{{color:#A9B3C6;font-size:13px;margin:0 0 18px;font-style:italic}}
.tb{{display:flex;margin:0 0 18px}}
.tb button{{flex:1;margin:0 4px;background:#112540;color:#F4F4EF;border:1px solid #3A5378;border-radius:8px;padding:11px;font:16px Georgia,serif;-webkit-appearance:none}}
.tb button:first-child{{margin-left:0}}.tb button:last-child{{margin-right:0}}
.tb button.on{{background:#EFCE83;color:#0B1A33;border-color:#EFCE83}}
h2{{color:#EFCE83;font-weight:500;font-size:21px;margin:0}}
.psub{{color:#C7CEDB;font-size:14px;margin:0 0 14px}}
.nd{{background:#112540;border:1px solid #2A4270;border-radius:10px;padding:13px 15px}}
.nd.dash{{border-style:dashed}}
.nd.last{{border:1.5px solid #EFCE83}}.nd.last.dash{{border-style:dashed}}
.ref{{margin:0;color:#EFCE83;font-size:13px}}
h3{{margin:2px 0 4px;color:#EFCE83;font-size:18px;font-weight:500}}
.body{{margin:0;color:#F4F4EF;font-size:16px}}
.ar{{text-align:center;color:#EFCE83;font-size:20px;line-height:1;margin:5px 0}}
.ext{{margin:10px 0 6px;color:#C7CEDB;font-size:13px;font-style:italic}}
.note{{margin:18px 0 0;padding:13px 15px;border-left:3px solid #EFCE83;background:#12264A}}
.note h4{{margin:0 0 4px;color:#EFCE83;font-size:16px;font-weight:500}}
.note p{{margin:0;color:#F4F4EF;font-size:16px}}
.src{{margin:16px 0 0;color:#C7CEDB;font-size:14px}}.src p{{margin:0 0 4px}}
.src ul{{margin:0;padding-left:18px}}.src a{{color:#EFCE83}}
.js section{{display:none}}.js section.on{{display:block}}
section+section{{margin-top:36px}}.js section+section{{margin-top:0}}
.foot{{margin:22px 0 0;color:#A9B3C6;font-size:13px}}
</style></head><body><div class="wrap">
<h1>{e(r.findtext('title'))}</h1>
<p class="sub">{e(r.findtext('subtitle'))}</p>
<p class="scope">{e(r.findtext('scope'))}</p>
<div class="tb" id="tb"></div>
{''.join(secs)}
<p class="foot">Arrows show thematic development, not formal logical implication.</p>
</div>
<script>
(function(){{var d=document,secs=d.getElementsByTagName('section'),tb=d.getElementById('tb'),btns=[];
d.body.className='js';
function show(id){{for(var i=0;i<secs.length;i++){{secs[i].className=secs[i].id===id?'on':'';btns[i].className=secs[i].id===id?'on':'';btns[i].setAttribute('aria-pressed',secs[i].id===id?'true':'false');}}}}
for(var i=0;i<secs.length;i++){{(function(s){{var b=d.createElement('button');b.type='button';b.appendChild(d.createTextNode(s.getAttribute('data-label')));b.onclick=function(){{show(s.id);}};tb.appendChild(b);btns.push(b);}})(secs[i]);}}
show(secs[0].id);}})();
</script>
</body></html>'''
open(out, 'w').write(page)
