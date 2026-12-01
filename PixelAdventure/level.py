import math
import pygame
from settings import WORLD_WIDTH, GROUND_Y, SCREEN_HEIGHT


class Level:
    def __init__(self):
        self.platforms = [
            pygame.Rect(0, GROUND_Y, WORLD_WIDTH, SCREEN_HEIGHT - GROUND_Y),
            pygame.Rect(250, 395, 170, 20),
            pygame.Rect(510, 335, 160, 20),
            pygame.Rect(790, 400, 180, 20),
            pygame.Rect(1060, 350, 170, 20),
            pygame.Rect(1330, 300, 180, 20),
            pygame.Rect(1610, 390, 190, 20),
            pygame.Rect(1900, 335, 180, 20),
            pygame.Rect(2180, 390, 180, 20),
            pygame.Rect(2470, 330, 180, 20),
            pygame.Rect(2760, 390, 180, 20),
        ]
        self.coins = [
            pygame.Rect(x, y, 18, 18) for x, y in [
                (300, 355), (375, 355), (550, 295), (620, 295),
                (850, 360), (1120, 310), (1390, 260), (1460, 260),
                (1670, 350), (1960, 295), (2240, 350), (2520, 290),
                (2820, 350), (3000, 440)
            ]
        ]
        self.finish_x = 3100
        self.checkpoints = [pygame.Rect(1550, GROUND_Y - 75, 22, 75)]
        self.active_checkpoint = 0

    def draw(self, surface, camera_x):
        # Sky gradient-like bands
        surface.fill((137, 207, 242))
        pygame.draw.rect(surface, (180, 225, 245), (0, 250, 960, 290))
        pygame.draw.circle(surface, (255, 224, 125), (790, 85), 43)

        # Distant hills move slowly for a parallax effect
        for i in range(-1, 7):
            hx = i * 330 - (camera_x // 4) % 330
            pygame.draw.ellipse(surface, (155, 207, 169), (hx, 300, 390, 190))
        for i in range(-1, 6):
            hx = i * 420 - (camera_x // 2) % 420
            pygame.draw.ellipse(surface, (105, 183, 132), (hx, 365, 460, 150))

        # Clouds
        for i in range(-1, 6):
            cx = i * 250 - (camera_x // 3) % 250
            pygame.draw.circle(surface, (245, 251, 255), (cx + 40, 105), 19)
            pygame.draw.circle(surface, (245, 251, 255), (cx + 62, 96), 25)
            pygame.draw.circle(surface, (245, 251, 255), (cx + 88, 108), 18)

        for platform in self.platforms:
            r = platform.move(-camera_x, 0)
            pygame.draw.rect(surface, (119, 78, 58), r, border_radius=5)
            pygame.draw.rect(surface, (73, 177, 91), (r.x, r.y, r.width, 9), border_radius=4)
            pygame.draw.line(surface, (153, 111, 78), (r.x + 8, r.y + 14), (r.right - 8, r.y + 14), 2)

        # Coins gently rotate by changing their width
        for index, coin in enumerate(self.coins):
            cx = coin.centerx - camera_x
            pulse = abs(math.sin(pygame.time.get_ticks() / 180 + index)) 
            width = max(4, int(18 * pulse))
            pygame.draw.ellipse(surface, (222, 153, 25), (cx - width // 2, coin.centery - 10, width, 20))
            pygame.draw.ellipse(surface, (255, 211, 65), (cx - max(2, width // 2 - 3), coin.centery - 7, max(4, width - 6), 14))

        # Checkpoint flag
        checkpoint = self.checkpoints[0]
        flag_x = checkpoint.x - camera_x
        pygame.draw.line(surface, (80, 75, 65), (flag_x, GROUND_Y), (flag_x, GROUND_Y - 75), 4)
        flag_color = (255, 205, 70) if self.active_checkpoint else (160, 160, 170)
        pygame.draw.polygon(surface, flag_color, [
            (flag_x + 3, GROUND_Y - 73), (flag_x + 43, GROUND_Y - 61),
            (flag_x + 3, GROUND_Y - 48)
        ])

        flag_x = self.finish_x - camera_x
        pygame.draw.line(surface, (80, 75, 65), (flag_x, GROUND_Y), (flag_x, GROUND_Y - 105), 5)
        pygame.draw.polygon(surface, (240, 80, 90), [
            (flag_x + 3, GROUND_Y - 103), (flag_x + 60, GROUND_Y - 86),
            (flag_x + 3, GROUND_Y - 68)
        ])
