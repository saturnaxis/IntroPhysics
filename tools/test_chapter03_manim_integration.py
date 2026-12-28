import json,re,unittest
from pathlib import Path
from check_accepted_figures import check_accepted_figures
ROOT=Path(__file__).resolve().parents[1]
class ManimIntegration(unittest.TestCase):
    def test_media(self):
        n=json.loads((ROOT/'Chapter03/motion-along-1D.ipynb').read_text())
        for i,scene in [(7,'SecantToTangent'),(14,'MotionGraphs'),(41,'PursuitMotion')]:
            s=''.join(n['cells'][i]['source'])
            self.assertIn(':class: etamu-watch',s)
            self.assertIn('controls playsinline preload="metadata"',s)
            for path in [f'../_static/videos/{scene}.mp4',f'../_static/images/{scene}-poster.png']:
                self.assertIn(path,s); self.assertGreater((ROOT/'Chapter03'/path).stat().st_size,0)
            if i!=41: self.assertLess(s.index('{tab-item} Static figure'),s.index('{tab-item} Animation'))
        self.assertEqual(sum(c['cell_type']=='code' for c in n['cells']),15)
        self.assertEqual(sum(len(c.get('outputs',[])) for c in n['cells']),27)
    def test_protection(self):
        check_accepted_figures(ROOT)
        r=json.loads((ROOT/'Design/accepted-figure-registry.json').read_text())
        paths={x['path'] for x in r['files']}
        for scene in ['SecantToTangent','MotionGraphs','PursuitMotion']:
            self.assertIn(f'_static/videos/{scene}.mp4',paths)
            self.assertIn(f'_static/images/{scene}-poster.png',paths)
        self.assertIn('tools/manim/chapter03_manim.py',paths)
        self.assertIn('tools/manim/Chapter03_manim.ipynb',paths)
        self.assertIn('tools/manim/smooth_arrows.py',paths)
