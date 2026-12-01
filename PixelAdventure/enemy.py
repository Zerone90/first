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

    def update(self):
        self.rect.x += round(self.speed)
        if self.rect.left <= self.left: self.rect.left=self.left; self.speed=abs(self.speed)
        if self.rect.right >= self.right: self.rect.right=self.right; self.speed=-abs(self.speed)
        if self.flash: self.flash-=1

    def hit(self, damage):
        self.hp -= damage; self.flash=6
        return self.hp <= 0

    def draw(self, screen, camera):
        x,y=self.rect.x-camera,self.rect.y
        color=(250,245,230) if self.flash else ((95,205,120) if self.kind=="slime" else (150,95,185))
        pygame.draw.rect(screen,color,(x,y,self.rect.width,self.rect.height))
        pygame.draw.rect(screen,(40,42,55),(x+6,y+8,5,5))
        pygame.draw.rect(screen,(40,42,55),(x+self.rect.width-11,y+8,5,5))
        pygame.draw.rect(screen,(45,40,55),(x,y-7,self.rect.width,4))
        pygame.draw.rect(screen,(220,70,75),(x,y-7,int(self.rect.width*max(0,self.hp)/self.max_hp),4))
