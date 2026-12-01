"""Polished pixel-art RPG interface."""
import pygame
CREAM=(247,232,196); GOLD=(255,204,104); BORDER=(137,104,75)
def text(screen,msg,size,x,y,color=CREAM):
    font=pygame.font.Font(None,size); screen.blit(font.render(str(msg),True,color),(x,y))
def panel(screen,rect):
    pygame.draw.rect(screen,(17,19,32),rect)
    pygame.draw.rect(screen,(43,39,55),rect.inflate(-6,-6))
    pygame.draw.rect(screen,BORDER,rect,3)
    pygame.draw.rect(screen,(218,181,122),rect.inflate(-6,-6),1)
    pygame.draw.line(screen,(92,76,80),(rect.x+8,rect.y+8),(rect.right-8,rect.y+8),1)
def bar(screen,x,y,w,h,value,maximum,fill,back=(49,42,54)):
    pygame.draw.rect(screen,(17,16,27),(x-2,y-2,w+4,h+4))
    pygame.draw.rect(screen,back,(x,y,w,h))
    amount=max(0,min(w,int(w*value/max(1,maximum))))
    if amount:
        pygame.draw.rect(screen,fill,(x,y,amount,h))
        pygame.draw.line(screen,tuple(min(255,c+35) for c in fill),(x,y),(x+amount-1,y),1)
def draw_hud(screen,p,biome,quest):
    panel(screen,pygame.Rect(12,12,292,91))
    text(screen,f"LV {p.level}",25,23,19,GOLD)
    text(screen,p.weapon.upper(),19,95,23,(216,218,230))
    text(screen,f"{p.health}/{p.health_max}",18,24,47,(255,170,160))
    bar(screen,85,49,202,9,p.health,p.health_max,(207,67,78))
    text(screen,f"XP {p.xp}/{p.level*100}",17,24,69,(174,211,255))
    bar(screen,104,74,183,6,p.xp,p.level*100,(93,151,226))
    text(screen,f"◆ {p.coins}",20,24,86,GOLD)
    title=pygame.font.Font(None,25).render(biome,True,CREAM)
    plaque=pygame.Rect(365,13,title.get_width()+28,31); panel(screen,plaque); screen.blit(title,(plaque.x+14,plaque.y+8))
    q=pygame.font.Font(None,19).render(quest,True,(255,239,190))
    qrect=pygame.Rect(315,51,min(430,q.get_width()+24),27); panel(screen,qrect); screen.blit(q,(qrect.x+12,qrect.y+7))
def overlay(screen,title,lines):
    shade=pygame.Surface(screen.get_size(),pygame.SRCALPHA); shade.fill((10,10,24,205)); screen.blit(shade,(0,0))
    rect=pygame.Rect(170,95,620,350); panel(screen,rect)
    for x in (rect.x+10,rect.right-14):
        for y in (rect.y+10,rect.bottom-14): pygame.draw.rect(screen,GOLD,(x,y,4,4))
    title_img=pygame.font.Font(None,58).render(title,True,GOLD); screen.blit(title_img,title_img.get_rect(center=(480,151)))
    pygame.draw.line(screen,BORDER,(250,185),(710,185),2)
    for i,line in enumerate(lines): text(screen,line,25,220,218+i*39,CREAM)
    pygame.draw.line(screen,BORDER,(300,410),(660,410),1)
def inventory(screen,p):
    panel(screen,pygame.Rect(190,72,580,396)); text(screen,"BACKPACK",43,225,99,GOLD)
    pygame.draw.line(screen,BORDER,(220,145),(740,145),2)
    panel(screen,pygame.Rect(220,164,155,245)); text(screen,"EQUIPMENT",20,236,180,(203,204,220))
    pygame.draw.rect(screen,(49,68,101),(270,220,48,74)); pygame.draw.rect(screen,(224,177,119),(280,200,29,27)); pygame.draw.rect(screen,(64,43,40),(277,194,34,12))
    text(screen,"HERO",19,270,318,CREAM); text(screen,f"Gold: {p.coins}",20,240,357,GOLD)
    text(screen,"ITEMS",22,410,166,(203,204,220))
    for i,item in enumerate(p.inventory[:8]):
        row=pygame.Rect(402,195+i*25,335,22); pygame.draw.rect(screen,(33,31,46),row); pygame.draw.rect(screen,(91,76,91),row,1); pygame.draw.rect(screen,(221,179,93),(row.x+7,row.y+6,9,9)); text(screen,item,19,row.x+25,row.y+4,CREAM)
    text(screen,f"Weapon: {p.weapon}    Potions: {p.potions}",20,410,411,(255,220,140))
    text(screen,"I: close    H: drink potion",19,410,437,(180,188,211))
