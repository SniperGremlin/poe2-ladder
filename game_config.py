"""Canonical league and ascendancy metadata for PoE2 full release."""
import json
from pathlib import Path

CONFIG = json.loads(Path(__file__).with_name('game_config.json').read_text(encoding='utf-8'))
CLASS_GROUPS = CONFIG['classes']
LEAGUE_NAMES = CONFIG['seasonal_leagues'] + CONFIG['permanent_leagues']
