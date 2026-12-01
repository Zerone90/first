import pygame


class Slime:
    def __init__(self, x, y, left_limit, right_limit, color=(80, 205, 115), speed=2):
        self.rect = pygame.Rect(x, y, 36, 25)
        self.left_limit = left_limit
        self.right_limit = right_limit
        self.speed = speed
        self.color = color
        self.animation_timer = 0

    def update(self):
        self.animation_timer += 1
        self.rect.x += self.speed
        if self.rect.left <= self.left_limit:
            self.rect.left = self.left_limit
            self.speed = abs(self.speed)
        elif self.rect.right >= self.right_limit:
            self.rect.right = self.right_limit
            self.speed = -abs(self.speed)

    def draw(self, surface, camera_x):
        x = self.rect.x - camera_x
        squash = 2 if self.animation_timer % 36 < 5 else 0
        body = pygame.Rect(x, self.rect.y + squash, 36, 25 - squash)
        pygame.draw.ellipse(surface, self.color, body)
        pygame.draw.circle(surface, (255, 255, 255), (x + 12, self.rect.y + 10), 5)
        pygame.draw.circle(surface, (255, 255, 255), (x + 25, self.rect.y + 10), 5)
        pygame.draw.circle(surface, (35, 55, 45), (x + 13, self.rect.y + 10), 2)
        pygame.draw.circle(surface, (35, 55, 45), (x + 26, self.rect.y + 10), 2)
