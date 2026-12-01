# Pixel Adventure 3D — Realms of Aether

A new 3D version of Pixel Adventure built with Python and the Ursina Engine. This is a separate project folder; the original Pygame version is preserved.

## Install and run

Requires Python 3.12 or newer. Your existing Python 3.13 installation meets this requirement.

```bash
python -m pip install -r requirements.txt
python main.py
```

## Controls

- A / D: Move left and right
- Space / W / Up: Jump
- J: Sword attack
- E: Talk to the merchant
- H: Use a health potion
- F5: Save
- F9: Load
- Esc: Quit

## Current prototype

- Third-person 3D side-scrolling camera
- Four themed regions: Emerald Forest, Crystal Caves, Frost Peaks and Dark Castle
- 3D terrain, raised platforms, scenery, coins, merchant, portal and enemies
- Basic jumping, enemy patrols, sword attacks, health, gold, XP and saving

This is the first 3D conversion pass. The models are built from 3D primitives so the game runs without external asset downloads. Custom character models, animation rigs, detailed textures, sound and a more complete quest system can be added in later passes.
