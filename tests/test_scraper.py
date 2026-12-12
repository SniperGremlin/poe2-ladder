import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import scraper
from game_config import CLASS_GROUPS, LEAGUE_NAMES

class ScraperTests(unittest.TestCase):
    def test_roster(self):
        self.assertEqual(len(LEAGUE_NAMES), 8)
        self.assertEqual(len({a for group in CLASS_GROUPS.values() for a in group}), 26)
        self.assertEqual(CLASS_GROUPS['Duelist'], ['Knight', 'Master at Arms'])
        self.assertEqual(CLASS_GROUPS['Shadow'], ['Assassin', 'Infiltrator'])
        self.assertNotIn('Forbidden Rites', scraper.LEAGUES)

    def test_empty_response_preserves_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'ladder_standard.json'
            path.write_text('{"count": 1, "entries": [{"character": "keep-me"}]}')
            before = path.read_bytes()
            with patch.object(scraper, 'DATA_DIR', Path(directory)), patch.object(scraper, 'scrape_league', return_value=[]):
                with self.assertRaises(ValueError):
                    scraper.scrape_and_save('Standard', scraper.LEAGUES['Standard'])
            self.assertEqual(path.read_bytes(), before)

    def test_unknown_league(self):
        with self.assertRaises(ValueError): scraper.main(['not-a-league'])

    def test_parsing(self):
        self.assertEqual(scraper.parse_character_cell('Example (Dead)'), ('Example', True, False))
        self.assertEqual(scraper.parse_character_cell('Example (Retired)'), ('Example', False, True))
        self.assertEqual(scraper.parse_experience('41,373,801'), 41373801)
