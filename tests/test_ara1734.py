import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara1734.core import analyze, demo_input, grafico_svg, REC_TEXTS, TITLES
from ara1734.server import handle, health_json
from ara1734.web import PAGE
ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestCore(unittest.TestCase):
    def test_demo_score(self):
        r = analyze(demo_input()); self.assertTrue(40 < r["score"] < 95)
    def test_metrics_count(self):
        self.assertEqual(len(analyze(demo_input())["metrics"]), 4)
    def test_example(self):
        with open(os.path.join(ROOT, "exemplo", "down.json"), encoding="utf-8") as f:
            self.assertGreater(analyze(json.load(f))["score"], 0)
    def test_clamp(self):
        r = analyze({**demo_input(), "down": 9999})
        self.assertTrue(0 <= r["score"] <= 100)
    def test_grafico(self):
        self.assertTrue(grafico_svg().startswith("<svg"))
        self.assertEqual(grafico_svg(), grafico_svg())
    def test_rec_trilingual(self):
        for l in ("en", "pt", "es"):
            self.assertTrue(REC_TEXTS[l]["rec_high"]); self.assertTrue(TITLES[l])
    def test_health(self):
        self.assertEqual(health_json(), '{"ok":true,"agente":"ara1734","porta":17340}')
    def test_api(self):
        self.assertEqual(handle("GET", "/api/demo")[0], 200)
        code, _, body = handle("POST", "/api/call", "{}")
        self.assertEqual(code, 200); self.assertIn('"chips"', body)
        self.assertEqual(handle("GET", "/nope")[0], 404)
    def test_page_trilingual(self):
        self.assertIn("localStorage", PAGE); self.assertIn("ara1734-lang", PAGE)
        m = re.search(r"const I18N = (\{.*?\});", PAGE, re.S)
        I = json.loads(m.group(1))
        self.assertEqual(sorted(I["en"]), sorted(I["pt"]))
        self.assertEqual(sorted(I["en"]), sorted(I["es"]))
        self.assertGreaterEqual(len(I["en"]), 20)
    def test_readmes(self):
        for f in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                t = fh.read()
            self.assertIn("README.pt-BR.md", t); self.assertIn("assets/demo.gif", t)

if __name__ == "__main__":
    unittest.main()
