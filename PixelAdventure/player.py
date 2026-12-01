import pygame
from settings import GRAVITY, PLAYER_SPEED, PLAYER_JUMP

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 34, 48)
        self.velocity_y = 0
        self.on_ground = False
        self.health = 3
        self.invulnerable_timer = 0
        self.coins = 0

    def update(self, keys, platforms):
        dx = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += PLAYER_SPEED
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.velocity_y = PLAYER_JUMP
            self.on_ground = False

        self.rect.x += dx
        for platform in platforms:
            if self.rect.colliderect(platform):
                if dx > 0:
                    self.rect.right = platform.left
                elif dx < 0:
                    self.rect.left = platform.right

        self.velocity_y += GRAVITY
        self.rect.y += int(self.velocity_y)
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.velocity_y > 0:
                    self.rect.bottom = platform.top
                    self.velocity_y = 0
                    self.on_ground = True
                elif self.velocity_y < 0:
                    self.rect.top = platform.bottom
                    self.velocity_y = 0

        self.rect.left = max(0, self.rect.left)
        if self.invulnerable_timer > 0:
            self.invulnerable_timer -= 1

    def take_damage(self):
        if self.invulnerable_timer == 0:
            self.health -= 1
            self.invulnerable_timer = 90

    def draw(self, surface, camera_x):
        if self.invulnerable_timer > 0 and (self.invulnerable_timer // 6) % 2 == 0:
            return
        x, y = self.rect.x - camera_x, self.rect.y
        pygame.draw.rect(surface, (255, 166, 65), (x + 3, y + 15, 28, 29), border_radius=9)
        pygame.draw.circle(surface, (255, 205, 145), (x + 17, y + 12), 15)
        pygame.draw.circle(surface, (45, 45, 65), (x + 12, y + 11), 2)
        pygame.draw.circle(surface, (45, 45, 65), (x + 22, y + 11), 2)
        pygame.draw.arc(surface, (100, 55, 45), (x + 12, y + 13, 11, 7), 0, 3.14, 2)
        pygame.draw.ellipse(surface, (75, 55, 85), (x, y + 40, 17, 8))
        pygame.draw.ellipse(surface, (75, 55, 85), (x + 18, y + 40, 17, 8))
