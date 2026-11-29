"""Starttest der Streamlit-Oberfläche (ohne Upload)."""

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).with_name("app.py"))


class AppStartTests(unittest.TestCase):
    def test_app_starts_without_error(self):
        at = AppTest.from_file(APP, default_timeout=30).run()
        self.assertFalse(at.exception, [e.value for e in at.exception])
        self.assertEqual(at.title[0].value, "FallKlar")

    def test_invalid_checklist_is_reported(self):
        at = AppTest.from_file(APP, default_timeout=30).run()
        at.sidebar.text_area[0].set_value("kein json").run()
        self.assertFalse(at.exception)
        self.assertTrue(any("Checkliste ungültig" in e.value for e in at.error))


if __name__ == "__main__":
    unittest.main()
