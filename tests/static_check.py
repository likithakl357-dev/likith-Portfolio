import json, re, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
from html.parser import HTMLParser
ROOT=Path(__file__).resolve().parents[1]
STATIC=ROOT/'src/main/resources/static'
class CheckHTML(HTMLParser):
    def __init__(self): super().__init__(); self.ids=set(); self.refs=[]; self.local=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids, f"Duplicate id: {a['id']}"
            self.ids.add(a['id'])
        if 'href' in a:
            h=a['href'];
            if h.startswith('#'): self.refs.append(h[1:])
            elif not re.match(r'^(https?:|mailto:)',h): self.local.append(h.split('#')[0].split('?')[0])
        if 'src' in a and not re.match(r'^https?:',a['src']): self.local.append(a['src'])
for file in STATIC.glob('*.html'):
    p=CheckHTML();p.feed(file.read_text());assert all(x in p.ids for x in p.refs),(file,p.refs-p.ids if isinstance(p.refs,set) else p.refs)
    assert all((STATIC/x).exists() for x in p.local if x), (file,p.local)
    print('PASS HTML IDs, anchors and assets:',file.name)
data=json.loads((STATIC/'data/projects.json').read_text());assert len(data)==19;assert len({p['id'] for p in data})==len(data);assert sum(p['featured'] for p in data)==3
required={'id','title','category','label','stack','description','problem','approach','contribution','features','repo','featured','art'}
for p in data:
    assert set(p)==required and re.fullmatch('[a-z0-9-]+',p['id']);assert isinstance(p['stack'],list) and p['stack'];assert isinstance(p['features'],list) and p['features'];assert p['repo'] is None or p['repo'].startswith('https://github.com/likithakl357-dev/')
print('PASS project schema: 19 unique projects, 3 featured')
ET.parse(ROOT/'pom.xml');print('PASS Maven XML syntax')
subprocess.run(['node','--check',str(STATIC/'js/app.js')],check=True);print('PASS JavaScript syntax')
