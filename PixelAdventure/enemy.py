import pygame

class Slime:
    def __init__(self, x, y, left_limit, right_limit):
        self.rect = pygame.Rect(x, y, 36, 25)
        self.left_limit = left_limit
        self.right_limit = right_limit
        self.speed = 2

    def update(self):
        self.rect.x += self.speed
        if self.rect.left <= self.left_limit or self.rect.right >= self.right_limit:
            self.speed *= -1

    def draw(self, surface, camera_x):
        x = self.rect.x - camera_x
        pygame.draw.ellipse(surface, (80, 205, 115), (x, self.rect.y, 36, 25))
        pygame.draw.circle(surface, (255, 255, 255), (x + 12, self.rect.y + 10), 5)
        pygame.draw.circle(surface, (255, 255, 255), (x + 25, self.rect.y + 10), 5)
        pygame.draw.circle(surface, (35, 55, 45), (x + 13, self.rect.y + 10), 2)
        pygame.draw.circle(surface, (35, 55, 45), (x + 26, self.rect.y + 10), 2)
