import hashlib,json,tempfile,unittest
from pathlib import Path
from check_accepted_figures import check_accepted_figures

class DirectiveProtection(unittest.TestCase):
    def test_scoped_protection(self):
        block='```{figure-md} stable\n<img src="a.svg">\n\nCaption\n```'
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'Design').mkdir()
            registry={'files':[],'notebooks':[],'markdown_directives':[{'path':'book.ipynb','label':'stable','sha256':hashlib.sha256(block.encode()).hexdigest()}]}
            (root/'Design/accepted-figure-registry.json').write_text(json.dumps(registry))
            def write(s):
                (root/'book.ipynb').write_text(json.dumps({'cells':[{'cell_type':'markdown','source':s}]}))
            for s in (block,'Revised prose\n\n'+block+'\n\nOther prose'):
                write(s);check_accepted_figures(root)
            for s in (block.replace('Caption','Changed'),block.replace('a.svg','b.svg'),block.replace('<img',' :width: 50%\n<img'),block+'\n\n'+block,'No figure',block[:-3],block.replace('stable','renamed')):
                with self.subTest(s=s):
                    write(s)
                    with self.assertRaises(ValueError):check_accepted_figures(root)
