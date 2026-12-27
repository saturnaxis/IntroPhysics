"""Source contracts for the two static-first kinematics slope figures."""
import json, re, unittest
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
ROOT=Path(__file__).resolve().parents[1]
class SlopeIntegration(unittest.TestCase):
    def test_native_pairs(self):
        n=json.loads((ROOT/'Chapter03/motion-along-1D.ipynb').read_text())
        for i,label,asset,mode in [(7,'velocity-slope-fig','velocity-slope.svg','position'),(17,'acceleration-slope-fig','acceleration-slope.svg','acceleration')]:
            s=''.join(n['cells'][i]['source'])
            block=re.search(r'``````\{etamu-tab-figure\}\n:label: '+label+r'\n:caption: ([^\n]+)\n(.*?)\n``````',s,re.S)
            self.assertIsNotNone(block)
            b=block[2]; self.assertIn('Figure Credit:',block[1])
            self.assertLess(b.index('{tab-item} Static figure'),b.index('{tab-item} Interactive'))
            self.assertIn('{image} figures/'+asset,b)
            self.assertTrue((ROOT/'Chapter03/figures'/asset).is_file())
            url=re.search(r'<iframe class="etamu-interactive" src="([^"]+)" title="[^"]+" loading="lazy">',b)[1]
            self.assertEqual(parse_qs(urlsplit(url).query),{'mode':[mode]})
            self.assertTrue((ROOT/'Chapter03'/urlsplit(url).path).is_file())
            self.assertIn('href="'+url+'" target="_blank" rel="noopener noreferrer"',b)
            self.assertEqual(sum(''.join(c['source']).count(':label: '+label+'\n') for c in n['cells']),1)
        self.assertEqual(sum(len(c.get('outputs',[])) for c in n['cells']),27)
    def test_bridge(self):
        s=(ROOT/'_static/interactives/kinematics-slope.html').read_text()
        self.assertIn('id="etamu-activity"',s)
        self.assertIn('src="bridge.js"',s)
if __name__=='__main__': unittest.main()
