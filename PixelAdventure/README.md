# Pixel Adventure 2.0 — Realms of Aether

A pixel-art RPG platformer built with Python and Pygame. The visual pass adds a dedicated procedural pixel-art renderer, biome palettes, layered parallax scenery, textured terrain, decorative props, detailed character and monster drawings, animated collectibles, a glowing portal, and a redesigned RPG interface. No external art files are required yet.

## Features
- Four connected regions: Emerald Forest, Crystal Caves, Frost Peaks and Dark Castle.
- Side-scrolling platforming, jumping, collectible gold and checkpoints.
- Sword combat, enemy health, hit feedback, monster drops, gold and experience.
- Character progression: XP, levels, increasing maximum health and stronger attacks.
- Backpack, health potions and weapon equipment.
- Merchant quest: defeat five monsters, then bring 30 gold to buy an Iron Sword.
- JSON save/load for character stats, equipment, inventory and quest progress.
- Graphics-focused pass: four distinct biome palettes, gradient skies, parallax mountain silhouettes, clouds, stars, forest/cave/snow/castle scenery, textured platform surfaces, decorative props, shaded hero and monster sprites, animated coins and portal, and a redesigned HUD/menu/inventory.

## Run
```bash
python -m pip install -r requirements.txt
python main.py
```

## Controls
| Key | Action |
|---|---|
| A / D or arrows | Move |
| Space / W / Up | Jump |
| J | Sword attack |
| E | Talk to merchant / activate checkpoint |
| I | Open backpack |
| H | Drink health potion |
| F5 | Save |
| Enter | Start new adventure / resume |
| L | Load saved game from title screen |
| Esc | Pause / return to title from defeat |

## First quest
1. Find the merchant near the start of the forest and press E.
2. Defeat five monsters.
3. Collect at least 30 gold, then speak to the merchant again to buy the Iron Sword.
4. Explore the four regions and reach the castle portal.

## Files
- `main.py` — game loop and game states
- `settings.py` — display and physics settings
- `player.py` — movement, sword combat, potions and XP
- `enemy.py` — enemy AI, health and loot
- `world.py` — biomes, platforms, coins, checkpoints, merchant and portal
- `save_system.py` — JSON persistence
- `ui.py` — menus, HUD and backpack
