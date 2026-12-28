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

    def test_closed_candidate_scope(self):
        import shutil
        from check_accepted_figures import ROOT, CANDIDATE_RECORD, CANDIDATE_PATHS
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            registry = json.loads((ROOT/'Design/accepted-figure-registry.json').read_text())
            paths = {e['path'] for e in registry['files'] + registry['notebooks']}
            paths.update({'Design/accepted-figure-registry.json', CANDIDATE_RECORD, 'Design/CHAPTER02_TYPOGRAPHY_CANDIDATE.json'})
            for name in paths:
                dest = root/name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT/name, dest)
            check_accepted_figures(root)
            pending = any(c.get("pending_acceptance") for n in registry["notebooks"] for c in n["cells"])
            pending_directive = any(d.get("pending_acceptance") for d in registry.get("markdown_directives", []))
            if pending:
                with self.assertRaisesRegex(ValueError, "Corrected cell acceptance pending"):
                    check_accepted_figures(root, require_final=True)
            elif pending_directive:
                with self.assertRaisesRegex(ValueError, "Corrected directive acceptance pending"):
                    check_accepted_figures(root, require_final=True)
            else:
                check_accepted_figures(root, require_final=True)
            t = root / "Design/CHAPTER02_TYPOGRAPHY_CANDIDATE.json"
            original = t.read_bytes()
            t.write_bytes(original + b" ")
            with self.assertRaises(ValueError):
                check_accepted_figures(root)
            t.write_bytes(original)
            for name in sorted(CANDIDATE_PATHS) + ['_static/code-wrap.js', '_static/custom.css']:
                p = root/name
                original = p.read_bytes()
                p.write_bytes(original + b' ')
                with self.assertRaises(ValueError):
                    check_accepted_figures(root)
                p.write_bytes(original)
            p = root/CANDIDATE_RECORD
            record = json.loads(p.read_text())
            record['status'] = 'deployment-authorized; hosted visual acceptance pending'
            p.write_text(json.dumps(record))
            with self.assertRaises(ValueError):
                check_accepted_figures(root)
