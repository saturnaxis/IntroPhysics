"""Read-only source integration audit; pass consolidated notebook as argument."""
import json, re, sys
from pathlib import Path
from html.parser import HTMLParser
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '_ext'))
from etamu_reading_metadata import classify

class Tags(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.tags=[]; self.feed(source)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

def main(baseline):
    old=json.loads(Path(baseline).read_text()); new=json.loads((ROOT/'Chapter02/vectors.ipynb').read_text())
    assert {k:v for k,v in old.items() if k!='cells'} == {k:v for k,v in new.items() if k!='cells'}
    assert len(old['cells'])==len(new['cells'])
    assert [i for i,(a,b) in enumerate(zip(old['cells'],new['cells'])) if a!=b]==[12,27,34,66]
    names=['distance-displacement','vector-addition','vector-components','vector-products']
    labels=['displacement-path-fig','geometric-construction-example','direction-angle-example']
    titles=set()
    for i,name in zip([12,27,34,66],names):
        a=''.join(old['cells'][i]['source']); b=''.join(new['cells'][i]['source'])
        tags=Tags(b).tags; url='../_static/interactives/'+name+'.html'
        frames=[d for t,d in tags if t=='iframe' and d.get('src')==url]; links=[d for t,d in tags if t=='a' and d.get('href')==url]
        assert len(frames)==len(links)==1
        f,l=frames[0],links[0]; assert f['loading']=='lazy' and f['class']=='etamu-interactive' and f['title'] and f['title'] not in titles; titles.add(f['title'])
        assert l['target']=='_blank' and set(l['rel'].split())=={'noopener','noreferrer'} and l['class']=='etamu-activity-link'
        assert (ROOT/'Chapter02'/url).is_file()
        assert b.count('Open interactive in a new tab')==1
        if i in (27,34):
            restored=re.sub(r'````\{tab-item\} Interactive\n.*?\n````\n', '', b, count=1, flags=re.S)
            assert restored.strip()==a.strip() or re.sub(r'\n{2,}', '\n\n',restored.strip())==re.sub(r'\n{2,}', '\n\n',a.strip())
        elif i==66:
            restored=re.sub(r'```\{admonition\} Explore: Dot and cross products\n.*?\n```\n\n','',b,count=1,flags=re.S); assert restored==a
        else:
            caption=re.search(r'\{figure-md\} displacement-path-fig\n:width: 95%\n!\[(.*?)\]\((.*?)\)\n\n(.*?)\n```',a,re.S)
            assert caption and ':caption: '+caption[3] in b and ':alt: '+caption[1] in b and '{image} '+caption[2] in b
            assert ':label: '+labels[0] in b
        print(i,name,'source checks passed')
    for label in labels: assert sum(':'+ 'label: '+label in ''.join(c['source']) for c in new['cells'])==1
    before,after=classify(old),classify(new); assert before['diagnostics']==after['diagnostics']==[]
    print('Reading metadata baseline:',before['counts']); print('Reading metadata candidate:',after['counts'])
    assert all(before['counts'][k]==after['counts'][k] for k in ['examples','checkpoints','assignments','reference','code_lines','outputs','example_count'])
    print('Conceptual delta requires parsed reconciliation:',after['counts']['conceptual']-before['counts']['conceptual'])
if __name__=='__main__': main(sys.argv[1])
