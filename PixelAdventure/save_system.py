"""Small JSON save system stored beside the game."""
import json
from pathlib import Path
SAVE_PATH=Path(__file__).with_name("savegame.json")
def save_game(player,quest):
    data={"health":player.health,"health_max":player.health_max,"level":player.level,"xp":player.xp,"coins":player.coins,"potions":player.potions,"weapon":player.weapon,"inventory":player.inventory,"checkpoint":list(player.checkpoint),"quest":quest}
    SAVE_PATH.write_text(json.dumps(data,indent=2),encoding="utf-8")
def load_game():
    if not SAVE_PATH.exists(): return None
    try: return json.loads(SAVE_PATH.read_text(encoding="utf-8"))
    except (OSError,ValueError): return None
