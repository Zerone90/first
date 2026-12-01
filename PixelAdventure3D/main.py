"""Pixel Adventure 3D — a third-person 3D prototype made with Ursina.

Run: python -m pip install -r requirements.txt
     python main.py
"""
from ursina import *
from pathlib import Path
import json
import math

app = Ursina()
window.title = "Pixel Adventure 3D — Realms of Aether"
window.borderless = False
window.exit_button.visible = False
window.fps_counter.enabled = True
window.color = color.rgb(115, 175, 220)

SAVE_FILE = Path(__file__).with_name("savegame_3d.json")
WORLD_END = 112

# --- Palette and world -------------------------------------------------------
BIOMES = [
    (0, 28, "EMERALD FOREST", color.rgb(78, 145, 83), color.rgb(42, 94, 57)),
    (28, 56, "CRYSTAL CAVES", color.rgb(67, 91, 145), color.rgb(39, 54, 91)),
    (56, 84, "FROST PEAKS", color.rgb(153, 190, 218), color.rgb(105, 145, 179)),
    (84, 112, "DARK CASTLE", color.rgb(105, 76, 108), color.rgb(59, 43, 69)),
]
platforms = []
coins = []
enemies = []
quest = 0
message = ""
message_until = 0
health = 100
gold = 0
xp = 0
level = 1
potions = 2
facing = 1
velocity_y = 0
on_ground = False
attack_cooldown = 0
invulnerability = 0


def biome_at(x):
    for start, end, name, sky, ground in BIOMES:
        if start <= x < end:
            return name, sky, ground
    return BIOMES[-1][2:]


def block(position, scale, tint, name="Terrain"):
    obj = Entity(model="cube", position=position, scale=scale, color=tint,
                 collider="box", name=name)
    platforms.append(obj)
    return obj


# Continuous ground is built in biome-colored sections.
for start, end, name, sky, ground in BIOMES:
    block(((start + end) / 2, -0.6, 0), (end - start, 1.2, 8), ground, name + " ground")
    # Raised, layered scenery gives each region a distinct silhouette.
    for i in range(9):
        x = start + 1.5 + i * 2.8
        h = 2.5 + (i * 7 % 5) * 0.7
        Entity(model="cube", position=(x, h / 2 - 0.05, 4.8),
               scale=(2.8, h, 1.1), color=ground, collider=None)
    for i in range(5):
        x = start + 3 + i * 5
        if name == "EMERALD FOREST":
            Entity(model="cylinder", position=(x, 1.4, 2.7), scale=(0.45, 2.8, 0.45),
                   color=color.rgb(105, 71, 43))
            Entity(model="sphere", position=(x, 3.2, 2.7), scale=(2.2, 2.5, 2.2),
                   color=color.rgb(47, 119, 69))
        elif name == "CRYSTAL CAVES":
            Entity(model="diamond", position=(x, 1.0, 2.7), scale=(1.0, 2.3, 1.0),
                   color=color.rgb(82, 208, 230), rotation=(0, 0, 7))
        elif name == "FROST PEAKS":
            Entity(model="cone", position=(x, 1.4, 2.7), scale=(1.6, 3.0, 1.6),
                   color=color.rgb(207, 229, 245))
        else:
            Entity(model="cube", position=(x, 1.3, 2.7), scale=(1.5, 2.6, 1.5),
                   color=color.rgb(79, 63, 88))
            Entity(model="cone", position=(x, 2.8, 2.7), scale=(1.8, 1.2, 1.8),
                   color=color.rgb(52, 42, 62))

# Floating platforms and their coins.
platform_data = [
    (8, 2.5, 3), (13, 4.0, 3), (19, 2.5, 3),
    (32, 2.5, 3), (38, 4.0, 3), (45, 2.5, 3),
    (60, 2.5, 3), (66, 4.0, 3), (73, 2.5, 3),
    (88, 2.5, 3), (95, 4.0, 3), (103, 2.5, 3),
]
for x, y, width in platform_data:
    block((x, y, 0), (width, 0.65, 3), color.rgb(105, 115, 130), "Floating platform")
    for cx in (x - 0.5, x + 0.5):
        coin = Entity(model="cylinder", position=(cx, y + 1.25, -0.15),
                      scale=(0.48, 0.13, 0.48), rotation=(90, 0, 0),
                      color=color.rgb(255, 203, 54), collider=None)
        coins.append(coin)

# Small props along the path.
for x in range(2, 110, 4):
    name, _, _ = biome_at(x)
    tint = color.rgb(55, 130, 75) if name == "EMERALD FOREST" else (
        color.rgb(75, 180, 220) if name == "CRYSTAL CAVES" else (
        color.rgb(220, 235, 246) if name == "FROST PEAKS" else color.rgb(105, 77, 110)))
    Entity(model="sphere", position=(x, 0.45, 1.6), scale=0.55, color=tint)

# --- Player: assembled 3D adventurer ----------------------------------------
player = Entity(position=(2, 1.05, 0), collider="box", scale=(0.8, 1.8, 0.7))
Entity(parent=player, model="cube", y=0.05, scale=(0.72, 0.85, 0.5),
       color=color.rgb(47, 91, 150))
Entity(parent=player, model="cube", y=0.62, scale=(0.64, 0.62, 0.62),
       color=color.rgb(225, 174, 126))
Entity(parent=player, model="sphere", y=0.88, scale=(0.72, 0.42, 0.68),
       color=color.rgb(73, 43, 36))
Entity(parent=player, model="cube", x=-0.19, y=-0.63, scale=(0.22, 0.5, 0.28),
       color=color.rgb(43, 42, 57))
Entity(parent=player, model="cube", x=0.19, y=-0.63, scale=(0.22, 0.5, 0.28),
       color=color.rgb(43, 42, 57))
sword = Entity(parent=player, model="cube", position=(0.58, -0.05, -0.05),
               scale=(0.12, 0.9, 0.12), rotation=(0, 0, -25),
               color=color.rgb(205, 225, 240), enabled=False)
Entity(parent=player, model="cube", position=(0.58, -0.48, -0.05),
       scale=(0.3, 0.09, 0.15), color=color.rgb(150, 99, 54))

# Merchant and exit portal.
merchant = Entity(position=(5, 0.9, -1.3), model="cube", scale=(0.8, 1.7, 0.8),
                  color=color.rgb(116, 81, 150))
Entity(parent=merchant, model="sphere", y=0.58, scale=0.75, color=color.rgb(226, 178, 137))
portal = Entity(model="torus", position=(109, 2.1, 0), scale=(2.1, 3.2, 0.5),
                color=color.rgb(83, 224, 255), rotation=(90, 0, 0))
Entity(model="cube", position=(109, 0.12, 0), scale=(2.8, 0.2, 2.8),
       color=color.rgb(54, 67, 100))

# Enemies patrol the route.
for x in (16, 25, 35, 49, 62, 78, 91, 101):
    brute = x in (49, 78, 101)
    enemy = Entity(position=(x, 0.7 if not brute else 1.0, -0.2),
                   model="sphere" if not brute else "cube",
                   scale=(1.2, 0.9, 1.0) if not brute else (1.25, 2.0, 1.0),
                   color=color.rgb(68, 190, 125) if not brute else color.rgb(137, 84, 160),
                   collider="box")
    enemy.hp = 2 if not brute else 5
    enemy.home = x
    enemy.direction = 1
    enemy.brute = brute
    enemies.append(enemy)

# --- UI ----------------------------------------------------------------------
hud = Text(position=(-0.86, 0.46), scale=1.05, background=True)
hint = Text(position=(-0.86, -0.45), scale=0.85, background=True)
notice = Text(position=(-0.25, 0.34), scale=1.15, color=color.yellow)
crosshair = Text("+", origin=(0, 0), position=(0, 0), scale=1.2, color=color.white)


def say(text, seconds=3):
    global message, message_until
    message = text
    message_until = time.time() + seconds
    notice.text = text


def save_game():
    data = {"health": health, "gold": gold, "xp": xp, "level": level,
            "potions": potions, "quest": quest, "x": player.x}
    SAVE_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    say("Game saved!")


def load_game():
    global health, gold, xp, level, potions, quest
    if not SAVE_FILE.exists():
        say("No save file yet.")
        return
    try:
        data = json.loads(SAVE_FILE.read_text(encoding="utf-8"))
        health = data.get("health", 100)
        gold = data.get("gold", 0)
        xp = data.get("xp", 0)
        level = data.get("level", 1)
        potions = data.get("potions", 2)
        quest = data.get("quest", 0)
        player.x = max(1, min(WORLD_END - 3, data.get("x", 2)))
        say("Saved adventure loaded!")
    except (OSError, ValueError):
        say("Save file could not be read.")


def update_hud():
    biome, _, _ = biome_at(player.x)
    objective = ("Talk to the merchant [E]" if quest == 0 else
                 "Defeat 5 monsters" if quest == 1 else
                 "Return to the merchant [E]" if quest == 2 else
                 "Reach the portal")
    hud.text = (f"HP {health}/100    GOLD {gold}    LV {level}    XP {xp}\n"
                f"POTIONS {potions}    {biome}\n{objective}")
    hint.text = "A/D: Move   SPACE: Jump   J: Attack   E: Interact   H: Potion   F5: Save   F9: Load"


def input(key):
    global health, potions, quest, gold, xp, level, attack_cooldown
    if key == "escape":
        application.quit()
    elif key == "f5":
        save_game()
    elif key == "f9":
        load_game()
    elif key == "h":
        if potions > 0 and health < 100:
            potions -= 1
            health = min(100, health + 40)
            say("Potion used.")
    elif key == "e":
        if distance(player.position, merchant.position) < 3:
            if quest == 0:
                quest = 1
                say("Quest accepted: defeat five monsters!")
            elif quest == 2 and gold >= 20:
                gold -= 20
                quest = 3
                say("The merchant gives you an enchanted sword!")
            elif quest == 2:
                say("Bring 20 gold to receive your sword.")
            else:
                say("Merchant: explore the realms and stay safe.")
        elif distance(player.position, portal.position) < 4:
            say("The portal is ready!")
    elif key == "j" and attack_cooldown <= 0:
        sword.enabled = True
        attack_cooldown = 0.45
        for foe in enemies[:]:
            if distance(player.position, foe.position) < 2.8 and (foe.x - player.x) * facing >= -0.4:
                foe.hp -= 1
                if foe.hp <= 0:
                    enemies.remove(foe)
                    destroy(foe)
                    gold += 4 if not foe.brute else 10
                    xp += 25 if not foe.brute else 60
                    if xp >= level * 100:
                        xp -= level * 100
                        level += 1
                        health = 100
                        say(f"Level up! You are now level {level}.")
                    elif quest == 1:
                        defeated = 8 - len(enemies)
                        if defeated >= 5:
                            quest = 2
                            say("Quest complete! Return to the merchant.")
                else:
                    say("Hit!")
    update_hud()


def update():
    global velocity_y, on_ground, health, gold, quest, attack_cooldown, invulnerability, facing
    dt = min(time.dt, 0.04)
    speed = 7.5
    move = held_keys["d"] - held_keys["a"]
    if move:
        facing = 1 if move > 0 else -1
        player.x += move * speed * dt
        player.rotation_y = 0 if facing > 0 else 180
    player.x = max(0.8, min(WORLD_END - 1.5, player.x))

    # Side-view platform physics with a 3D scene and real depth.
    velocity_y -= 22 * dt
    player.y += velocity_y * dt
    on_ground = False
    feet = player.y - 0.9
    hit = raycast(Vec3(player.x, feet + 0.12, player.z), Vec3(0, -1, 0),
                  distance=0.32, ignore=[player])
    if hit.hit and velocity_y <= 0:
        player.y = hit.world_point.y + 0.9
        velocity_y = 0
        on_ground = True
    if player.y < -8:
        player.position = (max(1, player.x - 4), 1.05, 0)
        velocity_y = 0
        health = max(1, health - 15)
        say("You fell! Watch your step.")

    # Enemy patrols and contact damage.
    for foe in enemies:
        foe.x += foe.direction * (1.3 if not foe.brute else 0.9) * dt
        if abs(foe.x - foe.home) > 2.5:
            foe.direction *= -1
        if distance(player.position, foe.position) < 1.25 and invulnerability <= 0:
            health -= 8 if not foe.brute else 15
            invulnerability = 1.0
            say("You were hit!")
            if health <= 0:
                health = 100
                player.position = (2, 1.05, 0)
                say("You were defeated. Back to the beginning.")

    # Collectible coins.
    for coin in coins[:]:
        coin.rotation_y += 100 * dt
        coin.y = coin.y + math.sin(time.time() * 3 + coin.x) * 0.001
        if distance(player.position, coin.position) < 1.25:
            gold += 1
            coins.remove(coin)
            destroy(coin)

    if player.x >= WORLD_END - 2:
        say("Realm conquered! Press F5 to save your progress.", 5)

    if attack_cooldown > 0:
        attack_cooldown -= dt
        if attack_cooldown <= 0:
            sword.enabled = False
    if invulnerability > 0:
        invulnerability -= dt
        player.color = color.rgba(255, 255, 255, 150) if int(time.time() * 12) % 2 else color.white
    else:
        player.color = color.white

    camera.position = lerp(camera.position, Vec3(player.x + 1.5, player.y + 5.5, -14), 5 * dt)
    camera.look_at(player.position + Vec3(0, 0.6, 0))
    _, sky, _ = biome_at(player.x)
    window.color = sky
    portal.rotation_z += 18 * dt
    if time.time() > message_until:
        notice.text = ""
    update_hud()


def jump():
    global velocity_y, on_ground
    if on_ground:
        velocity_y = 9.5


# Ursina input callbacks use the global input() function; jump is handled here.
def input(key):
    global health, potions, quest, gold, xp, level, attack_cooldown, velocity_y, on_ground
    if key in ("space", "w", "up arrow") and on_ground:
        velocity_y = 9.5
        on_ground = False
        return
    if key == "escape":
        application.quit()
    elif key == "f5":
        save_game()
    elif key == "f9":
        load_game()
    elif key == "h":
        if potions > 0 and health < 100:
            potions -= 1
            health = min(100, health + 40)
            say("Potion used.")
    elif key == "e":
        if distance(player.position, merchant.position) < 3:
            if quest == 0:
                quest = 1
                say("Quest accepted: defeat five monsters!")
            elif quest == 2 and gold >= 20:
                gold -= 20
                quest = 3
                say("The merchant gives you an enchanted sword!")
            elif quest == 2:
                say("Bring 20 gold to receive your sword.")
            else:
                say("Merchant: explore the realms and stay safe.")
    elif key == "j" and attack_cooldown <= 0:
        sword.enabled = True
        attack_cooldown = 0.45
        for foe in enemies[:]:
            if distance(player.position, foe.position) < 2.8 and (foe.x - player.x) * facing >= -0.4:
                foe.hp -= 1
                if foe.hp <= 0:
                    enemies.remove(foe)
                    destroy(foe)
                    gold += 4 if not foe.brute else 10
                    xp += 25 if not foe.brute else 60
                    if xp >= level * 100:
                        xp -= level * 100
                        level += 1
                        health = 100
                        say(f"Level up! Level {level}!")
                    if quest == 1 and len(enemies) <= 3:
                        quest = 2
                        say("Quest complete! Return to the merchant.")
    update_hud()


update_hud()
say("Welcome to Realms of Aether — explore the 3D world!", 5)
app.run()
