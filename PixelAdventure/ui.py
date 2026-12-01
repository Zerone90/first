import pygame

def draw_text(surface, text, size, color, center):
    font = pygame.font.Font(None, size)
    image = font.render(text, True, color)
    surface.blit(image, image.get_rect(center=center))

def draw_hud(surface, player):
    font = pygame.font.Font(None, 30)
    surface.blit(font.render(f"Coins: {player.coins}", True, (45, 55, 75)), (20, 18))
    surface.blit(font.render(f"Health: {'♥ ' * player.health}", True, (190, 55, 75)), (20, 48))

def draw_overlay(surface, title, subtitle):
    shade = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    shade.fill((20, 30, 50, 155))
    surface.blit(shade, (0, 0))
    draw_text(surface, title, 72, (255, 255, 255), (480, 220))
    draw_text(surface, subtitle, 32, (255, 240, 180), (480, 290))
