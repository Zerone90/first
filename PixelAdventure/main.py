import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE, WORLD_WIDTH
from player import Player
from enemy import Slime
from level import Level
from ui import draw_hud, draw_overlay


def new_game():
    level = Level()
    player = Player(70, 380)
    enemies = [
        Slime(600, 455, 540, 730),
        Slime(1180, 455, 1050, 1320),
        Slime(1830, 455, 1700, 1930),
        Slime(2380, 455, 2250, 2550),
    ]
    return level, player, enemies


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    level, player, enemies = new_game()
    state = "menu"
    camera_x = 0
    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if state == "playing":
                        state = "paused"
                    elif state == "paused":
                        state = "playing"

                if event.key == pygame.K_RETURN:
                    if state in ("menu", "won", "lost"):
                        level, player, enemies = new_game()
                        camera_x = 0
                        state = "playing"
                    elif state == "paused":
                        state = "playing"

        keys = pygame.key.get_pressed()

        if state == "playing":
            player.update(keys, level.platforms)

            for enemy in enemies[:]:
                enemy.update()
                if player.rect.colliderect(enemy.rect):
                    if player.velocity_y > 0 and player.rect.bottom - enemy.rect.top < 18:
                        enemies.remove(enemy)
                        player.velocity_y = -9
                    else:
                        player.take_damage()

            for coin in level.coins[:]:
                if player.rect.colliderect(coin):
                    level.coins.remove(coin)
                    player.coins += 1

            if player.rect.top > SCREEN_HEIGHT:
                player.health = 0

            if player.health <= 0:
                state = "lost"
            elif player.rect.centerx >= level.finish_x:
                state = "won"

            camera_x = max(
                0,
                min(player.rect.centerx - SCREEN_WIDTH // 2, WORLD_WIDTH - SCREEN_WIDTH)
            )

        level.draw(screen, camera_x)

        if state != "menu":
            for enemy in enemies:
                enemy.draw(screen, camera_x)
            player.draw(screen, camera_x)
            draw_hud(screen, player)

        if state == "menu":
            draw_overlay(screen, "PIXEL ADVENTURE", "Press ENTER to start")
        elif state == "paused":
            draw_overlay(screen, "PAUSED", "Press ESC or ENTER to continue")
        elif state == "won":
            draw_overlay(screen, "YOU WIN!", f"Coins: {player.coins}  |  Press ENTER")
        elif state == "lost":
            draw_overlay(screen, "GAME OVER", "Press ENTER to try again")

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
