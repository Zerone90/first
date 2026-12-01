"""Pixel-art HUD, menus, inventory and dialogue panels."""
import pygame
SCREEN_CENTER=480
def text(screen,msg,size,x,y,color=(250,245,225)):
    font=pygame.font.Font(None,size); screen.blit(font.render(msg,True,color),(x,y))
def panel(screen,rect):
    pygame.draw.rect(screen,(29,27,43),rect); pygame.draw.rect(screen,(222,190,125),rect,3)
def draw_hud(screen,p,biome,quest):
    panel(screen,pygame.Rect(12,12,275,82))
    text(screen,f"LV {p.level}  {p.weapon}",24,24,20)
    text(screen,f"HP {p.health}/{p.health_max}",21,24,46,(255,135,135))
    text(screen,f"XP {p.xp}/{p.level*100}   GOLD {p.coins}",20,24,68,(255,220,110))
    text(screen,biome,25,SCREEN_CENTER-100,18)
    text(screen,quest,18,SCREEN_CENTER-150,48,(255,245,190))
def overlay(screen,title,lines):
    shade=pygame.Surface(screen.get_size(),pygame.SRCALPHA); shade.fill((12,12,25,190)); screen.blit(shade,(0,0))
    panel(screen,pygame.Rect(210,115,540,310))
    font=pygame.font.Font(None,54); img=font.render(title,True,(255,220,140)); screen.blit(img,img.get_rect(center=(480,165)))
    for i,line in enumerate(lines): text(screen,line,25,255,225+i*38)
def inventory(screen,p):
    panel(screen,pygame.Rect(240,100,480,340)); text(screen,"BACKPACK",38,275,125)
    text(screen,f"Weapon: {p.weapon}",27,275,185); text(screen,f"Gold: {p.coins}     Potions: {p.potions}",25,275,225)
    text(screen,"Items:",25,275,270)
    for i,item in enumerate(p.inventory[:5]): text(screen,"- "+item,22,300,305+i*24)
    text(screen,"I: close   H: drink potion",20,275,405,(255,220,130))
