"""Enemies with patrol AI, health bars, damage and loot."""
import pygame

class Enemy:
    def __init__(self, x, y, left, right, kind="slime"):
        self.rect = pygame.Rect(x,y,30 if kind=="slime" else 38,26 if kind=="slime" else 42)
        self.left, self.right, self.kind = left, right, kind
        self.speed = 1.2 if kind=="slime" else 1.0
        self.hp = 35 if kind=="slime" else 90
        self.max_hp = self.hp
        self.damage = 8 if kind=="slime" else 15
        self.xp = 25 if kind=="slime" else 70
        self.coins = 4 if kind=="slime" else 12
        self.flash = 0
        self.anim = 0

    def update(self):
        self.anim += 1
        self.rect.x += round(self.speed)
        if self.rect.left <= self.left: self.rect.left=self.left; self.speed=abs(self.speed)
        if self.rect.right >= self.right: self.rect.right=self.right; self.speed=-abs(self.speed)
        if self.flash: self.flash-=1

    def hit(self, damage):
        self.hp -= damage; self.flash=6
        return self.hp <= 0

    def draw(self, screen, camera):
        x,y=self.rect.x-int(camera),self.rect.y
        squash=2 if self.anim%36<5 else 0
        hurt=self.flash>0
        if self.kind=="slime":
            body=(244,241,224) if hurt else (71,190,126)
            dark=(190,170,160) if hurt else (35,112,85)
            light=(255,255,255) if hurt else (157,240,174)
            pygame.draw.ellipse(screen,(25,36,42),(x+2,y+self.rect.height-3,27,7))
            pygame.draw.rect(screen,dark,(x+1,y+8+squash,28,17-squash))
            pygame.draw.rect(screen,body,(x+3,y+5+squash,24,17-squash))
            pygame.draw.rect(screen,light,(x+7,y+7,7,4))
            pygame.draw.rect(screen,(29,42,47),(x+8,y+14,4,6))
            pygame.draw.rect(screen,(29,42,47),(x+20,y+14,4,6))
            pygame.draw.rect(screen,(255,255,255),(x+9,y+14,1,2))
            pygame.draw.rect(screen,(255,255,255),(x+21,y+14,1,2))
            pygame.draw.rect(screen,(53,145,100),(x+13,y+22,5,2))
        else:
            skin=(248,240,222) if hurt else (145,91,172)
            pygame.draw.ellipse(screen,(25,29,40),(x+1,y+35,38,8))
            pygame.draw.rect(screen,(72,49,93),(x+5,y+15,28,25))
            pygame.draw.rect(screen,skin,(x+3,y+7,32,27))
            pygame.draw.rect(screen,(255,255,255) if hurt else (177,126,196),(x+8,y+10,18,7))
            pygame.draw.polygon(screen,(81,52,111),[(x+5,y+10),(x+10,y-2),(x+15,y+9)])
            pygame.draw.polygon(screen,(81,52,111),[(x+24,y+9),(x+31,y-2),(x+33,y+13)])
            pygame.draw.rect(screen,(255,210,96),(x+10,y+19,5,5))
            pygame.draw.rect(screen,(255,210,96),(x+24,y+19,5,5))
            pygame.draw.rect(screen,(48,31,59),(x+12,y+20,2,4))
            pygame.draw.rect(screen,(48,31,59),(x+26,y+20,2,4))
            pygame.draw.rect(screen,(85,54,106),(x+9,y+34,8,7))
            pygame.draw.rect(screen,(85,54,106),(x+23,y+34,8,7))
        if self.hp<self.max_hp:
            pygame.draw.rect(screen,(34,29,40),(x-1,y-9,self.rect.width+2,6))
            pygame.draw.rect(screen,(174,53,65),(x,y-8,self.rect.width,4))
            pygame.draw.rect(screen,(104,205,115),(x,y-8,int(self.rect.width*max(0,self.hp)/self.max_hp),4))
