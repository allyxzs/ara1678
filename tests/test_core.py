import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara1678.core import DEMO, analyze, grafico, helper, level
from ara1678.web import PAGINA
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo(self):
        s = analyze(DEMO); self.assertEqual(s["count"], 6); self.assertGreater(s["total"], 0); self.assertTrue(s["top"])
    def test_empty(self): self.assertEqual(analyze([])["count"], 0)
    def test_helper(self): self.assertAlmostEqual(helper(10, 5), 500.0, places=3)
    def test_level(self): self.assertEqual(level(1e9), "high")
    def test_grafico(self): self.assertEqual(grafico(), grafico()); self.assertIn("<svg", grafico())
    def test_trilingual(self):
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1678-lang"):
            self.assertIn(needle, PAGINA)
        d = json.loads(re.search(r"const I18N=(\{.*?\});let lang", PAGINA, re.S).group(1))
        self.assertEqual(sorted(d["pt"]), sorted(d["en"])); self.assertEqual(sorted(d["es"]), sorted(d["en"]))
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            t = open(os.path.join(ROOT, f), encoding="utf-8").read()
            self.assertIn("README.pt-BR.md", t); self.assertIn("README.es.md", t)

if __name__ == "__main__":
    unittest.main()
