import json
import re
import unittest
from pathlib import Path


class WhyValaTest(unittest.TestCase):
    # Editorial exception per VAL-6043 / VAL-6065 (CEO direction Dec 31): the
    # Why Vala article uses the authoritative editorial script rather than the
    # standard guide template, so it is asserted on its own invariants here.
    def test_native_guide(self):
        root = Path(__file__).resolve().parents[1]
        slug = "plans-and-usage/why-vala"
        groups = json.loads((root / "docs.json").read_text())["navigation"]["groups"]
        self.assertEqual([g["group"] for g in groups if slug in g["pages"]], ["Plans & Usage"])
        source = (root / (slug + ".mdx")).read_text()
        self.assertIn('title: "Why Vala"', source)
        self.assertIn(
            'description: "Enterprise capabilities. Without an enterprise technology budget."',
            source,
        )
        # Title and subtitle live in frontmatter only so they render once.
        body = source.split("---\n", 2)[2]
        self.assertNotIn("# Why Vala", body)
        self.assertNotIn("Enterprise capabilities. Without an enterprise technology budget.", body)
        # Exact heading structure and order (including anchor used by app tests).
        self.assertEqual(
            re.findall(r"^(#{2,3}) (.+)$", body, re.M),
            [
                ("##", "Security and privacy by design"),
                ("##", "From information to intelligence"),
                ("##", "Intelligence that grows with every client"),
                ("##", "One connected platform"),
                ("##", "More than meets the eye"),
                ("##", "Built by experienced technology professionals"),
                ("##", "Enterprise capabilities at every scale"),
                ("##", "A platform that gets better with you"),
                ("##", "A technology partner in your corner"),
                ("##", "Where we're going"),
                ("###", "Intelligence that works alongside you"),
                ("###", "From answering questions to preparing work"),
                ("###", "A continuously improving Vala"),
                ("###", "More human, not less"),
            ],
        )
        # Native software comparison table with plain-text Otter, Fireflies.
        self.assertRegex(source, r"(?m)^\| Category \| Familiar platforms \| Vala capabilities \|$")
        self.assertRegex(
            source,
            r"(?m)^\| Transcription \| Otter, Fireflies \| Supported call transcription \|$",
        )
        # Speed highlight with native typography, no decorative containers.
        self.assertIn("**0.5 seconds per page**\n\nObserved ingestion rate", body)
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
            self.assertIn(f"* {label}", body)
        # No graphic figure placeholders or decorative containers.
        self.assertNotIn("[Figure", source)
        self.assertNotIn("<Steps>", source)
        self.assertNotIn("<Card", source)
        for target in re.findall(r"\]\(/([a-z/-]+)\)", source):
            self.assertTrue((root / (target + ".mdx")).is_file(), target)
