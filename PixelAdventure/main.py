import pygame

from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE, WORLD_WIDTH, GROUND_Y
from player import Player
from enemy import Slime
from level import Level
from ui import draw_hud, draw_overlay


def new_game():
    level = Level()
    player = Player(70, 380)
    enemies = [
        Slime(600, 455, 540, 730),
        Slime(1160, 455, 1050, 1300),
        Slime(1730, 455, 1640, 1840, color=(120, 145, 230), speed=2.5),
        Slime(2040, 455, 1950, 2150),
        Slime(2540, 455, 2450, 2650, color=(230, 135, 90), speed=3),
        Slime(2870, 455, 2800, 3000),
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

                if event.key in (pygame.K_LSHIFT, pygame.K_RSHIFT) and state == "playing":
                    player.start_dash()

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

            # Checkpoint activation
            if not level.active_checkpoint and player.rect.colliderect(level.checkpoints[0]):
                level.active_checkpoint = 1
                player.checkpoint_x = level.checkpoints[0].x + 30

            for enemy in enemies[:]:
                enemy.update()
                if player.rect.colliderect(enemy.rect):
                    if player.velocity_y > 0 and player.rect.bottom - enemy.rect.top < 19:
                        enemies.remove(enemy)
                        player.velocity_y = -9
                    else:
                        player.take_damage()

            for coin in level.coins[:]:
                if player.rect.colliderect(coin):
                    level.coins.remove(coin)
                    player.coins += 1

            if player.rect.top > SCREEN_HEIGHT:
                if level.active_checkpoint:
                    player.rect.topleft = (player.checkpoint_x, 380)
                    player.velocity_y = 0
                    player.health = max(1, player.health)
                else:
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
            draw_hud(
                screen, player, WORLD_WIDTH,
                bool(level.active_checkpoint), player.dash_cooldown == 0
            )

        if state == "menu":
            draw_overlay(
                screen, "PIXEL ADVENTURE", "THE LOST VALLEY",
                "ENTER: Start    A/D or Arrows: Move    SPACE: Jump twice"
            )
        elif state == "paused":
            draw_overlay(screen, "PAUSED", "Press ESC or ENTER to continue", "SHIFT: Dash")
        elif state == "won":
            draw_overlay(
                screen, "YOU WIN!", f"You collected {player.coins} coins!",
                "Press ENTER to play again"
            )
        elif state == "lost":
            draw_overlay(screen, "GAME OVER", "Your adventure has ended", "Press ENTER to try again")

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
