"""Pixel Adventure 2.0 - Realms of Aether."""
import pygame
from settings import SCREEN_WIDTH,SCREEN_HEIGHT,FPS,TITLE,WORLD_WIDTH,GROUND_Y
from player import Player
from enemy import Enemy
from world import World,BIOMES
from save_system import save_game,load_game
from ui import draw_hud,overlay,inventory,text

def start(saved=None):
    world=World(); player=Player(70,GROUND_Y-38,saved); enemies=[]
    for x in (380,900,1160,1510,1840,2140,2420,2780,3100,3420,3710,4100,4430,4760,5000):
        kind="brute" if x in (2420,3710,4760) else "slime"
        enemies.append(Enemy(x,GROUND_Y-(42 if kind=="brute" else 26),x-85,x+110,kind))
    return world,player,enemies,(saved or {}).get("quest",0)

def main():
    pygame.init(); screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT)); pygame.display.set_caption(TITLE); clock=pygame.time.Clock()
    saved=load_game(); world,player,enemies,quest=start(saved); state="menu"; camera=0; message=""; message_timer=0; running=True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type==pygame.QUIT: running=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_ESCAPE:
                    if state=="playing": state="paused"
                    elif state=="paused": state="playing"
                    elif state=="inventory": state="playing"
                    elif state=="dead": state="menu"
                if state=="menu" and event.key in (pygame.K_RETURN,pygame.K_n):
                    world,player,enemies,quest=start(); state="playing"
                elif state=="menu" and event.key==pygame.K_l and saved:
                    world,player,enemies,quest=start(saved); state="playing"
                elif state=="playing":
                    if event.key in (pygame.K_SPACE,pygame.K_w,pygame.K_UP): player.jump()
                    elif event.key==pygame.K_j: player.attack()
                    elif event.key==pygame.K_h:
                        if player.heal(): message="Potion used!"; message_timer=90
                    elif event.key==pygame.K_i: state="inventory"
                    elif event.key==pygame.K_F5:
                        save_game(player,quest); message="Game saved!"; message_timer=90
                    elif event.key==pygame.K_e:
                        if player.rect.inflate(70,30).colliderect(world.npc):
                            if quest==0: quest=1; message="Quest accepted: defeat 5 monsters!"; message_timer=180
                            elif quest==2 and player.coins>=30:
                                player.coins-=30; player.weapon="Iron Sword"
                                if "Iron Sword" not in player.inventory: player.inventory.append("Iron Sword")
                                quest=3; message="Iron Sword equipped!"; message_timer=180
                            else: message="Merchant: finish the hunt, then bring 30 gold."; message_timer=120
                        else:
                            for i,cp in enumerate(world.checkpoints):
                                if player.rect.inflate(45,30).colliderect(cp):
                                    world.active_checkpoint=i; player.checkpoint=(cp.x+20,GROUND_Y-38)
                                    message="Checkpoint reached! Press F5 to save."; message_timer=100
                        save_game(player,quest)
                elif state=="inventory" and event.key==pygame.K_i: state="playing"
                elif state=="paused" and event.key in (pygame.K_RETURN,pygame.K_ESCAPE): state="playing"
        if state=="playing":
            keys=pygame.key.get_pressed(); player.update(keys,world.platforms)
            if player.attack_timer:
                hitbox=player.attack_rect()
                for enemy in enemies[:]:
                    if hitbox.colliderect(enemy.rect) and enemy.hit(player.damage):
                        enemies.remove(enemy); player.coins+=enemy.coins; player.gain_xp(enemy.xp)
                        if quest==1:
                            quest+=1
                            if quest>=6: quest=2; message="Quest complete! Return to the merchant."; message_timer=180
            for enemy in enemies:
                enemy.update()
                if player.rect.colliderect(enemy.rect): player.hurt(enemy.damage)
            for coin in world.coins[:]:
                if player.rect.colliderect(coin): world.coins.remove(coin); player.coins+=1
            if player.rect.top>SCREEN_HEIGHT+80:
                player.rect.topleft=player.checkpoint; player.vy=0; player.hurt(10)
            if player.health<=0: state="dead"
            if player.rect.colliderect(world.portal): state="won"
            camera=max(0,min(player.rect.centerx-SCREEN_WIDTH//2,WORLD_WIDTH-SCREEN_WIDTH))
            if message_timer: message_timer-=1
        biome=next((b[2] for b in BIOMES if b[0]<=player.rect.centerx<b[1]),"DARK CASTLE")
        world.draw(screen,camera)
        for enemy in enemies: enemy.draw(screen,camera)
        player.draw(screen,camera)
        quest_label="QUEST: speak to merchant" if quest==0 else "QUEST: defeat 5 monsters" if quest==1 else "QUEST: return to merchant" if quest==2 else "QUEST: reach the castle portal"
        draw_hud(screen,player,biome,quest_label)
        if message_timer: text(screen,message,23,300,112,(255,240,160))
        if state=="menu": overlay(screen,"PIXEL ADVENTURE 2.0",["REALMS OF AETHER","ENTER: New adventure","L: Load saved game","A/D: Move   SPACE: Jump   J: Sword attack","E: Talk / interact   I: Inventory   H: Potion"])
        elif state=="paused": overlay(screen,"PAUSED",["ENTER / ESC: Resume","F5: Save your progress","I: Inventory   H: Use potion"])
        elif state=="inventory": inventory(screen,player)
        elif state=="dead": overlay(screen,"YOU HAVE FALLEN",["Your progress is saved when you press F5.","Press ESC to return to the title screen."])
        elif state=="won": overlay(screen,"REALM CONQUERED!",["You reached the castle portal!","F5 saves your character."])
        pygame.display.flip()
    pygame.quit()
if __name__=="__main__": main()
