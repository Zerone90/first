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
        x=int(self.rect.x-camera); bob=0 if not self.on_ground else (1 if abs(self.vx)>0 and self.animation%12<6 else 0)
        y=self.rect.y-9-bob
        pygame.draw.ellipse(surface,(29,35,42),(x-5,self.rect.bottom-3,36,7))
        step=2 if self.on_ground and abs(self.vx)>0 and self.animation%12<6 else 0
        pygame.draw.rect(surface,(38,34,48),(x+3,y+32,9,8))
        pygame.draw.rect(surface,(38,34,48),(x+15,y+32-step,9,8))
        pygame.draw.rect(surface,(90,54,43),(x+2,y+37,11,4))
        pygame.draw.rect(surface,(90,54,43),(x+14,y+37-step,11,4))
        pygame.draw.polygon(surface,(34,55,91),[(x+2,y+14),(x+23,y+13),(x+27,y+34),(x+1,y+34)])
        pygame.draw.rect(surface,(52,103,159),(x+5,y+14,16,18))
        pygame.draw.rect(surface,(83,145,190),(x+7,y+16,4,13))
        pygame.draw.rect(surface,(34,69,115),(x+17,y+17,4,14))
        pygame.draw.rect(surface,(224,177,119),(x+4,y+22,4,8))
        pygame.draw.rect(surface,(112,70,43),(x+4,y+28,19,4))
        pygame.draw.rect(surface,(245,196,91),(x+12,y+28,4,4))
        pygame.draw.rect(surface,(181,190,194),(x+17,y+13,7,7))
        pygame.draw.rect(surface,(225,171,121),(x+5,y+2,17,15))
        pygame.draw.rect(surface,(245,199,151),(x+7,y+5,12,9))
        pygame.draw.rect(surface,(66,42,38),(x+3,y,21,7))
        pygame.draw.rect(surface,(83,49,39),(x+4,y+4,5,7))
        pygame.draw.rect(surface,(83,49,39),(x+15,y+5,7,4))
        eye_x=x+(17 if self.facing>0 else 8)
        pygame.draw.rect(surface,(36,43,57),(eye_x,y+9,3,3))
        pygame.draw.rect(surface,(255,225,194),(eye_x,y+9,1,1))
        if self.attack_timer:
            sx=x+(22 if self.facing>0 else -10); sy=y+18
            blade=[(sx,sy),(sx+self.facing*25,sy-13),(sx+self.facing*29,sy-10),(sx+self.facing*4,sy+1)]
            pygame.draw.polygon(surface,(220,239,250),blade)
            pygame.draw.line(surface,(255,255,255),(sx+self.facing*5,sy-1),(sx+self.facing*23,sy-11),2)
            pygame.draw.line(surface,(179,117,59),(sx,sy+1),(sx-self.facing*5,sy+7),3)
        else:
            pygame.draw.line(surface,(188,207,220),(x+23,y+22),(x+29,y+34),3)
            pygame.draw.line(surface,(156,102,57),(x+22,y+22),(x+26,y+20),3)
