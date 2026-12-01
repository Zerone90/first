import pygame
from settings import WORLD_WIDTH, GROUND_Y, SCREEN_HEIGHT

class Level:
    def __init__(self):
        self.platforms = [
            pygame.Rect(0, GROUND_Y, WORLD_WIDTH, SCREEN_HEIGHT - GROUND_Y),
            pygame.Rect(260, 395, 170, 20),
            pygame.Rect(520, 335, 160, 20),
            pygame.Rect(790, 400, 180, 20),
            pygame.Rect(1080, 350, 170, 20),
            pygame.Rect(1370, 300, 180, 20),
            pygame.Rect(1660, 390, 190, 20),
            pygame.Rect(1970, 335, 180, 20),
            pygame.Rect(2260, 390, 180, 20),
        ]
        self.coins = [pygame.Rect(x, y, 18, 18) for x, y in [
            (310, 355), (385, 355), (565, 295), (625, 295),
            (850, 360), (1140, 310), (1430, 260), (1730, 350),
            (2030, 295), (2320, 350), (2500, 440)
        ]]
        self.finish_x = 2670

    def draw(self, surface, camera_x):
        surface.fill((135, 206, 245))
        pygame.draw.circle(surface, (255, 225, 105), (790, 85), 42)
        for x in range(-100, 1100, 250):
            pygame.draw.ellipse(surface, (115, 195, 145), (x - camera_x // 4, 350, 360, 180))

        for platform in self.platforms:
            r = platform.move(-camera_x, 0)
            pygame.draw.rect(surface, (135, 91, 62), r, border_radius=5)
            pygame.draw.rect(surface, (76, 180, 91), (r.x, r.y, r.width, 8), border_radius=4)

        for coin in self.coins:
            cx = coin.centerx - camera_x
            pygame.draw.circle(surface, (255, 198, 40), (cx, coin.centery), 10)
            pygame.draw.circle(surface, (255, 235, 130), (cx, coin.centery), 5)

        flag_x = self.finish_x - camera_x
        pygame.draw.line(surface, (90, 70, 55), (flag_x, GROUND_Y), (flag_x, GROUND_Y - 100), 5)
        pygame.draw.polygon(surface, (240, 80, 90), [
            (flag_x + 3, GROUND_Y - 98), (flag_x + 58, GROUND_Y - 82),
            (flag_x + 3, GROUND_Y - 65)
        ])
