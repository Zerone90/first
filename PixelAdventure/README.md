# Pixel Adventure

A beginner-friendly 2D cartoon platform game made with Python and Pygame.

## Features
- Keyboard movement, jumping, gravity, and platform collision
- Patrolling slime enemies
- Collectible coins and health counter
- Scrolling camera and finish flag
- Start, pause, win, and game-over screens
- Graphics drawn with Pygame; no external image assets needed

## Run
Open a terminal in this folder:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Controls
| Key | Action |
|---|---|
| A / Left Arrow | Move left |
| D / Right Arrow | Move right |
| Space / W / Up Arrow | Jump |
| Enter | Start, restart, continue |
| Escape | Pause / resume |

## Files
- main.py — game loop
- settings.py — shared settings
- player.py — player movement and drawing
- enemy.py — slime behavior
- level.py — platforms, coins, scenery, finish
- ui.py — HUD and overlays
