import hashlib,json,tempfile,unittest
from pathlib import Path
from check_accepted_figures import check_accepted_figures
class AcceptedFigures(unittest.TestCase):
    def test_current_registry(self):
        check_accepted_figures()
    def test_reject_asset_and_cell_changes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'Design').mkdir(); (root/'asset').write_bytes(b'accepted')
            cell={'source':['accepted'], 'outputs':[]}; (root/'book.ipynb').write_text(json.dumps({'cells':[cell]}))
            digest=lambda data:hashlib.sha256(data).hexdigest()
            registry={'files':[{'path':'asset','sha256':digest(b'accepted')}],'notebooks':[{'path':'book.ipynb','cells':[{'index':0,'sha256':digest(json.dumps(cell,sort_keys=True,separators=(',',':')).encode())}]}]}
            (root/'Design/accepted-figure-registry.json').write_text(json.dumps(registry));check_accepted_figures(root)
            (root/'asset').write_bytes(b'changed')
            with self.assertRaises(ValueError):check_accepted_figures(root)
            (root/'asset').write_bytes(b'accepted');cell['outputs']=[{'changed':True}];(root/'book.ipynb').write_text(json.dumps({'cells':[cell]}))
            with self.assertRaises(ValueError):check_accepted_figures(root)
