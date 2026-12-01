"""Procedural pixel-art rendering helpers for Realms of Aether."""
import math, random, pygame

PALETTES = {
 "EMERALD FOREST": ((105,177,192),(82,133,133),(47,102,88),(91,57,48),(71,151,79),(35,91,58)),
 "CRYSTAL CAVES": ((37,48,83),(49,64,104),(34,45,76),(48,43,70),(83,111,155),(35,45,80)),
 "FROST PEAKS": ((142,190,220),(111,157,192),(77,121,164),(83,104,128),(205,229,239),(93,139,173)),
 "DARK CASTLE": ((47,42,75),(76,59,91),(46,43,69),(54,43,55),(105,77,91),(42,34,52))
}
def pal(name): return PALETTES.get(name, PALETTES["EMERALD FOREST"])
def rect(s,c,x,y,w,h): pygame.draw.rect(s,c,(int(x),int(y),max(1,int(w)),max(1,int(h))))
def draw_background(s,camera,biome,tick):
 sky,far,near,soil,top,edge=pal(biome); w,h=s.get_size()
 for y in range(0,h,4):
  t=y/max(1,h); rect(s,tuple(int(v*(1-t*.22)) for v in sky),0,y,w,4)
 if biome=="CRYSTAL CAVES":
  for i in range(36):
   x=(i*137-int(camera*.12))%(w+40); y=22+(i*61)%210; v=120+int(30*math.sin(tick*.035+i)); rect(s,(v//2,v,min(255,v+35)),x,y,2,2)
 elif biome=="DARK CASTLE":
  for i in range(28):
   x=(i*173-int(camera*.08))%(w+20); y=20+(i*47)%180; rect(s,(226,180,155),x,y,2,2)
  pygame.draw.circle(s,(218,190,176),(w-130,83),27); pygame.draw.circle(s,sky,(w-116,76),25)
 else:
  sx=int(w-130-camera*.035)%(w+80); pygame.draw.circle(s,(255,226,153),(sx,82),29); pygame.draw.circle(s,(255,241,194),(sx,82),22)
 for layer,(color,height,speed,step) in enumerate(((far,185,.12,190),(near,125,.24,145))):
  off=int(camera*speed)%step
  for i in range(-2,w//step+3):
   x=i*step-off; peak=height+((i*47+layer*23)%75)
   pygame.draw.polygon(s,color,[(x-12,h-80),(x+step//2,h-peak),(x+step+12,h-80)])
   if biome=="FROST PEAKS":
    pygame.draw.polygon(s,(225,241,247),[(x+step//2,h-peak),(x+step//2-17,h-peak+30),(x+step//2,h-peak+22),(x+step//2+20,h-peak+34)])
   elif biome=="DARK CASTLE" and layer==0: rect(s,(45,37,61),x+step//2-12,h-peak+32,24,peak-30)
 for i in range(-1,7):
  x=(i*205-int(camera*.18)+int(tick*.18))%(w+160)-70; y=65+(i%3)*31
  color=(74,93,137) if biome=="CRYSTAL CAVES" else (82,69,103) if biome=="DARK CASTLE" else (221,239,233) if biome=="EMERALD FOREST" else (230,244,250)
  rect(s,color,x,y+8,62,13); rect(s,color,x+12,y,31,11); rect(s,tuple(max(0,v-12) for v in color),x+20,y+2,18,3)
 for i in range(-1,8):
  x=i*170-(int(camera*.42)%170)
  if biome=="EMERALD FOREST":
   rect(s,(38,84,65),x+28,280,12,105); rect(s,(45,111,72),x+2,256,64,40); rect(s,(56,132,78),x+13,240,43,28); rect(s,(74,151,82),x+24,229,21,20)
  elif biome=="DARK CASTLE":
   rect(s,(40,34,57),x+24,235,34,150); rect(s,(40,34,57),x+14,218,54,22); rect(s,(40,34,57),x+29,198,24,23)
  elif biome=="FROST PEAKS":
   rect(s,(92,133,163),x+18,275,35,100); rect(s,(112,157,185),x+3,290,65,22); rect(s,(220,238,245),x+25,263,18,13)
def draw_platform(s,p,camera,biome,seed=0):
 sky,far,near,soil,top,edge=pal(biome); r=p.move(-int(camera),0)
 if r.right< -8 or r.left>s.get_width()+8:return
 rect(s,soil,r.x,r.y,r.width,r.height); rect(s,edge,r.x,r.y+7,r.width,max(1,r.height-7)); rect(s,top,r.x,r.y,r.width,7); rect(s,tuple(min(255,v+28) for v in top),r.x,r.y,r.width,2)
 rng=random.Random(seed+p.x*17+p.y)
 for _ in range(max(3,r.width//13)):
  tx=rng.randint(r.x+3,max(r.x+3,r.right-5)); ty=rng.randint(r.y+11,max(r.y+11,r.bottom-4)); col=tuple(max(0,min(255,v+rng.choice((-18,-9,8,15)))) for v in soil); rect(s,col,tx,ty,rng.choice((3,4,6)),2)
 if biome=="EMERALD FOREST":
  for x in range(r.x+5,r.right-3,17): rect(s,(115,190,91),x,r.y-2,2,4); rect(s,(46,122,66),x+3,r.y+1,2,3)
 elif biome=="CRYSTAL CAVES":
  for x in range(r.x+18,r.right-12,67):
   pygame.draw.polygon(s,(75,190,218),[(x,r.y),(x+5,r.y-17),(x+10,r.y)]); pygame.draw.line(s,(177,247,255),(x+5,r.y-14),(x+5,r.y-2),1)
 elif biome=="FROST PEAKS":
  rect(s,(239,249,252),r.x,r.y,r.width,3)
  for x in range(r.x+8,r.right-4,29): rect(s,(185,220,235),x,r.y+9,8,2)
 else:
  for x in range(r.x+10,r.right-5,34): rect(s,(136,91,98),x,r.y+10,7,3); rect(s,(30,26,43),x+3,r.y+13,3,3)
def draw_coin(s,c,camera,tick,index):
 pulse=abs(math.sin(tick*.009+index*.8)); width=max(5,int(13*pulse)); x=c.centerx-int(camera); y=c.centery
 rect(s,(112,67,25),x-width//2-1,y-9,width+2,18); rect(s,(255,187,48),x-width//2,y-8,width,16)
 if width>7: rect(s,(255,231,130),x-2,y-5,3,10); rect(s,(255,248,187),x-1,y-5,1,4)
def draw_checkpoint(s,r,camera,active,tick):
 x=r.x-int(camera); pygame.draw.line(s,(61,52,59),(x+4,r.bottom),(x+4,r.top-27),4); color=(255,210,92) if active else (143,147,161)
 pygame.draw.polygon(s,color,[(x+7,r.top-26),(x+36,r.top-17),(x+7,r.top-7)]); rect(s,(255,245,180),x+7,r.top-26,3,8)
 if active:
  glow=pygame.Surface((42,48),pygame.SRCALPHA); pygame.draw.circle(glow,(255,211,100,35),(21,24),19+int(2*math.sin(tick*.08))); s.blit(glow,(x-15,r.top-42))
def draw_portal(s,r,camera,tick):
 x=r.x-int(camera); glow=pygame.Surface((78,112),pygame.SRCALPHA); pygame.draw.ellipse(glow,(132,91,255,45),(5,5,68,102)); s.blit(glow,(x-17,r.y-15))
 rect(s,(37,30,67),x,r.y,r.width,r.height); rect(s,(126,85,190),x+5,r.y+5,r.width-10,r.height-5); pygame.draw.ellipse(s,(190,145,255),(x+9,r.y+8,r.width-18,r.height-12),3)
 for i in range(5):
  px=x+11+((i*9+tick//3)%max(1,r.width-22)); py=r.y+12+((i*17+tick//2)%max(1,r.height-20)); rect(s,(238,219,255),px,py,2,2)
