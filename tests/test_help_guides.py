import json
import re
import unittest
from pathlib import Path


class HelpGuidesTest(unittest.TestCase):
    def test_guide_navigation_and_links(self):
        root = Path(__file__).resolve().parents[1]
        groups = json.loads((root / "docs.json").read_text())["navigation"]["groups"]
        pages = next(group["pages"] for group in groups if group["group"] == "Plans & Usage")
        usage = "plans-and-usage/understanding-your-usage"
        subscription = "plans-and-usage/managing-your-subscription"
        for slug in [usage, subscription]:
            self.assertEqual(pages.count(slug), 1)
        for slug in [usage, subscription, "administration/security", "administration/billing"]:
            source = (root / (slug + ".mdx")).read_text()
            self.assertEqual(re.findall(r"^## (.+)$", source, re.M), [
                "Overview", "When to use", "Prerequisites", "Step-by-step",
                "Best practices", "Common mistakes", "Related pages",
            ])
            for target in re.findall(r"\]\(/([a-z/-]+)\)", source):
                self.assertTrue((root / (target + ".mdx")).is_file(), target)
