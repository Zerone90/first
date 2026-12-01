# Pixel Adventure: The Lost Valley

A cartoon-style 2D platform game made with Python and Pygame. All visuals are drawn in Pygame, so no external art assets are required.

## Features
- Smooth keyboard movement and platform collisions
- Double jump and a rechargeable dash
- Animated player and patrolling slimes with different colors and speeds
- Collectible coins with a rotating effect
- Health, dash status, and level progress HUD
- Parallax hills and clouds
- Checkpoint, finish flag, pause, win, and game-over screens

## Run
Open a terminal in this folder and run:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Controls
| Key | Action |
|---|---|
| A / Left Arrow | Move left |
| D / Right Arrow | Move right |
| Space / W / Up Arrow | Jump; press again in the air for a double jump |
| Left Shift / Right Shift | Dash |
| Enter | Start, restart, or resume |
| Escape | Pause / resume |

## Project files
- `main.py` — game loop and game states
- `settings.py` — shared game settings
- `player.py` — player movement, double jump, dash, and drawing
- `enemy.py` — slime movement and drawing
- `level.py` — platforms, coins, scenery, checkpoint, and finish
- `ui.py` — HUD and overlay screens
