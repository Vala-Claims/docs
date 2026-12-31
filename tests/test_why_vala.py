import json
import re
import unittest
from pathlib import Path


class WhyValaTest(unittest.TestCase):
    # Editorial exception per VAL-6043 (CEO direction Dec 31): the Why Vala
    # article uses consolidated editorial copy, not the standard guide
    # template, so it is asserted on its own invariants here. The standard
    # template assertions for the other guides live in test_help_guides.py.
    def test_native_guide(self):
        root = Path(__file__).resolve().parents[1]
        slug = "plans-and-usage/why-vala"
        groups = json.loads((root / "docs.json").read_text())["navigation"]["groups"]
        self.assertEqual([g["group"] for g in groups if slug in g["pages"]], ["Plans & Usage"])
        source = (root / (slug + ".mdx")).read_text()
        self.assertIn('title: "Why Vala"', source)
        # Anchor used by native Help tests ("why-vala#security-and-privacy-by-design").
        self.assertIn("## Security and privacy by design", source)
        # Native software comparison table retained.
        self.assertRegex(source, r"(?m)^\| Category \| Familiar platforms \| Vala capabilities \|$")
        # Speed highlight with native typography, no decorative containers.
        self.assertIn("**0.5 seconds per page**", source)
        self.assertIn("*Observed ingestion rate*", source)
        # Seven processing capabilities listed in plain text.
        for label in [
            "Category assigned",
            "Summary created",
            "Document type identified",
            "Conditions analyzed",
            "Personal details extracted",
            "Claims review",
            "Made searchable",
        ]:
            self.assertIn(label, source)
        # No graphic figure placeholders (CEO direction: no attached/generated graphics).
        self.assertNotIn("[Figure", source)
        self.assertNotIn("<Steps>", source)
        self.assertNotIn("<Card", source)
        for target in re.findall(r"\]\(/([a-z/-]+)\)", source):
            self.assertTrue((root / (target + ".mdx")).is_file(), target)
