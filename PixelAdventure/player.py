"""Player character: platforming, combat, progression and equipment."""
import pygame
from settings import GRAVITY, PLAYER_SPEED, JUMP_POWER

class Player:
    def __init__(self, x, y, saved=None):
        saved = saved or {}
        self.rect = pygame.Rect(x, y, 26, 38)
        self.vx = self.vy = 0.0
        self.on_ground = False
        self.facing = 1
        self.health_max = int(saved.get("health_max", 100))
        self.health = min(self.health_max, int(saved.get("health", self.health_max)))
        self.level = int(saved.get("level", 1))
        self.xp = int(saved.get("xp", 0))
        self.coins = int(saved.get("coins", 0))
        self.potions = int(saved.get("potions", 2))
        self.weapon = saved.get("weapon", "Wooden Sword")
        self.attack_timer = 0
        self.attack_cooldown = 0
        self.invuln = 0
        self.animation = 0
        self.inventory = saved.get("inventory", ["Wooden Sword", "Health Potion"])
        self.checkpoint = tuple(saved.get("checkpoint", [x, y]))

    @property
    def damage(self):
        return {"Wooden Sword": 18, "Iron Sword": 28, "Crystal Blade": 42}.get(self.weapon, 18) + (self.level - 1) * 2

    def update(self, keys, platforms):
        self.animation += 1
        self.vx = 0
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.vx = -PLAYER_SPEED; self.facing = -1
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.vx = PLAYER_SPEED; self.facing = 1
        if self.attack_timer: self.attack_timer -= 1
        if self.attack_cooldown: self.attack_cooldown -= 1
        if self.invuln: self.invuln -= 1
        self.rect.x += round(self.vx)
        for p in platforms:
            if self.rect.colliderect(p):
                if self.vx > 0: self.rect.right = p.left
                elif self.vx < 0: self.rect.left = p.right
        self.vy = min(self.vy + GRAVITY, 14)
        self.rect.y += round(self.vy)
        self.on_ground = False
        for p in platforms:
            if self.rect.colliderect(p):
                if self.vy > 0:
                    self.rect.bottom = p.top; self.vy = 0; self.on_ground = True
                elif self.vy < 0:
                    self.rect.top = p.bottom; self.vy = 0
        self.rect.left = max(0, self.rect.left)

    def jump(self):
        if self.on_ground:
            self.vy = JUMP_POWER
            self.on_ground = False

    def attack(self):
        if self.attack_cooldown == 0:
            self.attack_timer = 9
            self.attack_cooldown = 22
            return True
        return False

    def attack_rect(self):
        x = self.rect.right if self.facing > 0 else self.rect.left - 34
        return pygame.Rect(x, self.rect.y + 5, 34, 28)

    def hurt(self, amount):
        if self.invuln == 0:
            self.health -= amount; self.invuln = 55
            self.vy = -5
            return True
        return False

    def heal(self):
        if self.potions and self.health < self.health_max:
            self.potions -= 1
            self.health = min(self.health_max, self.health + 45)
            return True
        return False

    def gain_xp(self, amount):
        self.xp += amount
        needed = self.level * 100
        leveled = False
        while self.xp >= needed:
            self.xp -= needed; self.level += 1
            self.health_max += 12; self.health = self.health_max
            leveled = True
            needed = self.level * 100
        return leveled

    def draw(self, surface, camera):
        if self.invuln and self.invuln // 5 % 2 == 0: return
        x, y = self.rect.x - camera, self.rect.y
        # Chunky 1x1-style pixel adventurer, drawn from crisp rectangles.
        pygame.draw.rect(surface, (48, 39, 61), (x+5,y+31,7,7))
        pygame.draw.rect(surface, (48, 39, 61), (x+16,y+31,7,7))
        pygame.draw.rect(surface, (51, 91, 156), (x+3,y+14,20,19))
        pygame.draw.rect(surface, (225, 166, 112), (x+5,y+3,17,14))
        pygame.draw.rect(surface, (91, 56, 45), (x+4,y,19,6))
        eye = x + (16 if self.facing > 0 else 8)
        pygame.draw.rect(surface, (35, 35, 48), (eye,y+9,3,3))
        if self.attack_timer:
            blade = self.attack_rect().move(-camera,0)
            pygame.draw.rect(surface, (220, 235, 255), blade)
            pygame.draw.rect(surface, (115, 170, 220), (blade.x,blade.y+5,blade.width,4))
