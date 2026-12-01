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
        self.decorations=self._make_decorations()
    def _make_decorations(self):
        import random
        items=[]
        for biome_index,start in enumerate((0,1300,2600,3900)):
            rng=random.Random(900+biome_index)
            for x in range(start+70,start+1240,95):
                kind=rng.choice(("plant","rock","plant","tuft")) if biome_index==0 else ("crystal" if biome_index==1 else "pine" if biome_index==2 else "rubble")
                items.append((x,kind,rng.randint(0,2)))
        return items
    def biome(self,x):
        for start,end,name,sky,ground in BIOMES:
            if start<=x<end: return name,sky,ground
        return BIOMES[-1][2:]
    def draw(self,screen,camera):
        from graphics import draw_background, draw_platform, draw_coin, draw_checkpoint, draw_portal
        tick=pygame.time.get_ticks()
        name,_,_=self.biome(camera+screen.get_width()//2)
        draw_background(screen,camera,name,tick)
        for i,p in enumerate(self.platforms): draw_platform(screen,p,camera,name,i)
        for i,c in enumerate(self.coins): draw_coin(screen,c,camera,tick,i)
        for i,cp in enumerate(self.checkpoints): draw_checkpoint(screen,cp,camera,i==self.active_checkpoint,tick)
        # Decorative props differ in each biome.
        for x,kind,variant in self.decorations:
            sx=x-int(camera)
            if not -40<=sx<=screen.get_width()+40: continue
            y=GROUND_Y
            if kind in ("plant","tuft"):
                pygame.draw.line(screen,(37,91,53),(sx,y),(sx-3,y-13),2)
                pygame.draw.line(screen,(50,135,67),(sx,y-2),(sx+5,y-18),3)
                pygame.draw.rect(screen,(116,183,79),(sx-5,y-19,5,4))
            elif kind=="rock":
                pygame.draw.rect(screen,(84,88,91),(sx-7,y-8,15,8))
                pygame.draw.rect(screen,(135,139,135),(sx-4,y-10,7,3))
            elif kind=="crystal":
                pygame.draw.polygon(screen,(63,164,202),[(sx-8,y),(sx,y-28-variant*5),(sx+7,y)])
                pygame.draw.line(screen,(184,245,255),(sx,y-24-variant*5),(sx,y-4),2)
            elif kind=="pine":
                pygame.draw.rect(screen,(75,67,62),(sx-3,y-15,6,15))
                for layer in range(3):
                    pygame.draw.polygon(screen,(55+layer*8,112+layer*9,139+layer*8),[(sx,y-48+layer*12),(sx-17+layer*4,y-12+layer*12),(sx+17-layer*4,y-12+layer*12)])
                pygame.draw.rect(screen,(230,244,250),(sx-2,y-45,4,5))
            else:
                pygame.draw.rect(screen,(82,68,83),(sx-8,y-8,16,8))
                pygame.draw.rect(screen,(132,97,105),(sx-5,y-11,7,4))
        # Merchant: shaded hood, face, robe and satchel.
        nx=self.npc.x-int(camera)
        pygame.draw.ellipse(screen,(24,30,40),(nx-4,self.npc.bottom-4,36,8))
        pygame.draw.rect(screen,(75,55,111),(nx+3,self.npc.y+13,22,27))
        pygame.draw.rect(screen,(117,86,157),(nx+6,self.npc.y+8,16,20))
        pygame.draw.rect(screen,(224,174,127),(nx+7,self.npc.y+5,14,13))
        pygame.draw.rect(screen,(49,39,67),(nx+5,self.npc.y+1,18,8))
        pygame.draw.rect(screen,(255,218,130),(nx+8,self.npc.y+10,3,2))
        pygame.draw.rect(screen,(135,90,53),(nx+19,self.npc.y+23,8,10))
        draw_portal(screen,self.portal,camera,tick)
