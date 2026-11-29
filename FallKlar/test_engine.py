import unittest

from engine import analyze, validate_rules


class EngineTests(unittest.TestCase):
    def docs(self, text):
        return [{"id": "1", "name": "test.txt", "pages": [{"page": 1, "text": text}]}]

    def test_source(self):
        r = analyze(self.docs("ANMELDEFORMULAR Test"), [{"name": "Anmeldung", "keywords": ["anmeldeformular"]}])
        self.assertEqual(r[0]["matches"][0]["page"], 1)
        self.assertIn("ANMELDEFORMULAR", r[0]["matches"][0]["excerpt"])

    def test_word_boundary(self):
        self.assertFalse(
            analyze(self.docs("Keineinwilligung"), [{"name": "E", "keywords": ["einwilligung"]}])[0]["matches"]
        )

    def test_multiline(self):
        self.assertTrue(
            analyze(self.docs("Anmeldung\nzur Beratung"), [{"name": "A", "keywords": ["anmeldung zur beratung"]}])[0][
                "matches"
            ]
        )

    def test_no_match(self):
        self.assertFalse(analyze(self.docs("Hallo"), [{"name": "A", "keywords": ["Nachweis"]}])[0]["matches"])

    def test_bad_rules(self):
        for rules in ([], [{"name": "x", "keywords": []}], [{"name": "x", "keywords": [""]}], None):
            with self.assertRaises(ValueError):
                validate_rules(rules)

    def test_negation_is_not_classified(self):
        self.assertTrue(
            analyze(self.docs("Einwilligung fehlt"), [{"name": "E", "keywords": ["Einwilligung"]}])[0]["matches"]
        )


if __name__ == "__main__":
    unittest.main()
