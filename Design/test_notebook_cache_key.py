import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from notebook_cache_key import key

class CacheKeyTests(unittest.TestCase):
    def test_execution_inputs(self):
        old = Path.cwd()
        with tempfile.TemporaryDirectory() as tmp:
            try:
                os.chdir(tmp)
                subprocess.run(["git","init","-q"], check=True)
                nb = {"metadata": {}, "cells": [
                    {"cell_type":"markdown","source":["prose"]},
                    {"cell_type":"code","source":["x=1"],"metadata":{},"outputs":[],"execution_count":1}]}
                p = Path("book.ipynb")
                p.write_text(json.dumps(nb))
                Path("data.csv").write_text("1")
                subprocess.run(["git","add","."],check=True)
                original = key()
                nb["cells"][0]["source"] = ["changed prose"]
                nb["cells"][1]["execution_count"] = 2
                p.write_text(json.dumps(nb))
                self.assertEqual(original,key())
                nb["cells"][1]["source"] = ["x=2"]
                p.write_text(json.dumps(nb))
                self.assertNotEqual(original,key())
                nb["cells"][1]["source"] = ["x=1"]
                p.write_text(json.dumps(nb))
                Path("data.csv").write_text("2")
                self.assertNotEqual(original,key())
            finally:
                os.chdir(old)
