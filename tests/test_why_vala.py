import json
import re
import unittest
from pathlib import Path


class WhyValaTest(unittest.TestCase):
    def test_native_guide(self):
        root = Path(__file__).resolve().parents[1]
        slug = "plans-and-usage/why-vala"
        groups = json.loads((root / "docs.json").read_text())["navigation"]["groups"]
        self.assertEqual([g["group"] for g in groups if slug in g["pages"]], ["Plans & Usage"])
        source = (root / (slug + ".mdx")).read_text()
        self.assertIn('title: "Why Vala"', source)
        self.assertEqual(re.findall(r"^## (.+)$", source, re.M), [
            "Overview", "When to use", "Prerequisites", "Step-by-step",
            "Best practices", "Common mistakes", "Related pages",
        ])
        sequences = re.findall(r"<Steps>(.*?)</Steps>", source, re.S)
        self.assertEqual([s.count("<Step title=") for s in sequences], [2, 4, 4])
        for target in re.findall(r"\]\(/([a-z/-]+)\)", source):
            self.assertTrue((root / (target + ".mdx")).is_file(), target)
