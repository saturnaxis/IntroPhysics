"""Source contracts for the accepted standalone Chapter 3 Explore activities."""
import json, re, unittest
from pathlib import Path
from check_accepted_figures import check_accepted_figures
ROOT = Path(__file__).resolve().parents[1]
class StandaloneIntegration(unittest.TestCase):
    def test_placements_and_assets(self):
        n = json.loads((ROOT/'Chapter03/motion-along-1D.ipynb').read_text())
        all_text = '\n'.join(''.join(c['source']) for c in n['cells'])
        for i, slug in [(22,'signed-motion'),(42,'free-fall'),(48,'signed-area')]:
            s = ''.join(n['cells'][i]['source'])
            url = '../_static/interactives/'+slug+'.html'
            blocks = re.findall(r'```\{admonition\} Explore:[^\n]+\n:class: etamu-explore\n.*?\n```',s,re.S)
            block, = [b for b in blocks if url in b]
            self.assertRegex(block,r'<iframe class="etamu-interactive" src="'+re.escape(url)+r'" title="[^"\n]+" loading="lazy"></iframe>')
            self.assertIn('href="'+url+'" target="_blank" rel="noopener noreferrer"',block)
            self.assertEqual(all_text.count('src="'+url+'"'),1)
            html = (ROOT/'Chapter03'/url).read_text()
            self.assertIn('id="etamu-activity"',html)
            self.assertIn('src="bridge.js"',html)
            for path in re.findall(r'(?:src|href)="([^"#]+)"',html):
                if not path.startswith(('http:', 'https:', 'data:')):
                    self.assertTrue((ROOT/'_static/interactives'/path).is_file(),path)
        self.assertLess(''.join(n['cells'][48]['source']).index('Explore: Signed-area'),''.join(n['cells'][48]['source']).index('Using these integrals'))
        self.assertEqual(sum(c['cell_type']=='code' for c in n['cells']),15)
        self.assertEqual(sum(len(c.get('outputs',[])) for c in n['cells']),27)
    def test_protection(self):
        check_accepted_figures(ROOT)
if __name__ == '__main__': unittest.main()
