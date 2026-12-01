"""Four connected biomes, platforms, collectibles, NPC and portal."""
import pygame
from settings import WORLD_WIDTH, GROUND_Y, SCREEN_HEIGHT
BIOMES=[(0,1300,"EMERALD FOREST",(91,158,105),(52,112,76)),(1300,2600,"CRYSTAL CAVES",(91,105,150),(50,62,100)),(2600,3900,"FROST PEAKS",(155,190,218),(91,130,174)),(3900,5200,"DARK CASTLE",(119,91,119),(65,48,77))]
class World:
    def __init__(self):
        self.platforms=[pygame.Rect(0,GROUND_Y,WORLD_WIDTH,SCREEN_HEIGHT-GROUND_Y)]
        for x,y,w in [(210,390,150),(470,330,150),(760,390,170),(1080,340,150),(1420,390,150),(1690,320,160),(1980,390,170),(2290,340,160),(2700,390,170),(3000,320,170),(3310,390,170),(3620,330,160),(4000,390,160),(4300,330,170),(4620,390,170),(4900,340,160)]:
            self.platforms.append(pygame.Rect(x,y,w,18))
        self.coins=[pygame.Rect(x,y,14,14) for x,y in [(245,355),(290,355),(510,295),(800,355),(1120,305),(1450,355),(1730,285),(2020,355),(2320,305),(2730,355),(3040,285),(3340,355),(3650,295),(4030,355),(4340,295),(4650,355),(4930,305)]]
        self.npc=pygame.Rect(610,GROUND_Y-42,28,42)
        self.portal=pygame.Rect(WORLD_WIDTH-110,GROUND_Y-82,44,82)
        self.checkpoints=[pygame.Rect(1320,GROUND_Y-54,20,54),pygame.Rect(2620,GROUND_Y-54,20,54),pygame.Rect(3920,GROUND_Y-54,20,54)]
        self.active_checkpoint=0
    def biome(self,x):
        for start,end,name,sky,ground in BIOMES:
            if start<=x<end: return name,sky,ground
        return BIOMES[-1][2:]
    def draw(self,screen,camera):
        name,sky,ground=self.biome(camera+480); screen.fill(sky)
        for i in range(-1,14):
            px=i*110-(camera//3)%110
            pygame.draw.polygon(screen,tuple(max(0,c-25) for c in sky),[(px,450),(px+55,180+(i%3)*25),(px+110,450)])
        for p in self.platforms:
            r=p.move(-camera,0)
            if r.right<0 or r.left>960: continue
            pygame.draw.rect(screen,(76,55,56),r); pygame.draw.rect(screen,ground,(r.x,r.y,r.width,7))
            for tx in range(r.x+8,r.right-8,24): pygame.draw.rect(screen,tuple(min(255,c+22) for c in ground),(tx,r.y+10,8,4))
        for c in self.coins:
            x=c.centerx-camera
            if -20<x<980:
                pygame.draw.rect(screen,(255,205,55),(x-5,c.y,10,14)); pygame.draw.rect(screen,(255,239,145),(x-2,c.y+3,3,7))
        for i,cp in enumerate(self.checkpoints):
            x=cp.x-camera; pygame.draw.rect(screen,(70,65,70),(x,cp.y,5,55))
            pygame.draw.rect(screen,(255,210,80) if i==self.active_checkpoint else (160,160,170),(x+5,cp.y,25,15))
        nx=self.npc.x-camera
        pygame.draw.rect(screen,(65,55,90),(nx,self.npc.y+12,28,30)); pygame.draw.rect(screen,(235,183,130),(nx+5,self.npc.y,18,16)); pygame.draw.rect(screen,(235,220,160),(nx+3,self.npc.y-3,22,6))
        px=self.portal.x-camera; pygame.draw.rect(screen,(75,45,125),(px,self.portal.y,44,82),4); pygame.draw.rect(screen,(130,100,220),(px+8,self.portal.y+9,28,66))
