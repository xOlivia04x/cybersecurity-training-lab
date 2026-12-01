import json
import unittest
from pathlib import Path
from scoring import RULES, score

class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads(Path(__file__).with_name('system_config.json').read_text())

    def test_initial_score(self):
        self.assertEqual(score(self.config), 0)

    def test_one_fix(self):
        self.config['firewall_enabled'] = True
        self.assertEqual(score(self.config), 10)

    def test_all_fixes(self):
        self.assertEqual(score({k: v for k, v, _ in RULES}), 100)

    def test_longer_password(self):
        self.config['minimum_password_length'] = 20
        self.assertEqual(score(self.config), 10)

    def test_invalid_types(self):
        self.config['firewall_enabled'] = 1
        self.config['minimum_password_length'] = '15'
        self.assertEqual(score(self.config), 0)

    def test_missing_settings(self):
        self.assertEqual(score({}), 0)

if __name__ == '__main__':
    unittest.main()
