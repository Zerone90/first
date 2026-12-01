import pygame

DARK = (35, 43, 65)
CREAM = (255, 245, 215)


def draw_text(surface, text, size, color, center):
    font = pygame.font.Font(None, size)
    image = font.render(text, True, color)
    surface.blit(image, image.get_rect(center=center))


def draw_hud(surface, player, world_width, checkpoint_active, dash_ready):
    # HUD panel
    panel = pygame.Surface((250, 92), pygame.SRCALPHA)
    panel.fill((255, 255, 255, 185))
    surface.blit(panel, (14, 14))

    font = pygame.font.Font(None, 29)
    small = pygame.font.Font(None, 22)
    surface.blit(font.render(f"COINS  {player.coins}", True, DARK), (28, 22))
    hearts = "♥ " * player.health if player.health else "0"
    surface.blit(font.render(f"HEALTH  {hearts}", True, (190, 55, 75)), (28, 49))

    # Dash cooldown indicator
    dash_text = "DASH READY" if dash_ready else "DASH RECHARGING"
    dash_color = (30, 135, 105) if dash_ready else (115, 115, 125)
    surface.blit(small.render(dash_text, True, dash_color), (28, 76))

    # Level progress
    bar_x, bar_y, bar_w = 300, 24, 360
    pygame.draw.rect(surface, (255, 255, 255), (bar_x, bar_y, bar_w, 12), border_radius=6)
    progress = max(0, min(1, player.rect.centerx / world_width))
    pygame.draw.rect(surface, (255, 190, 70), (bar_x, bar_y, int(bar_w * progress), 12), border_radius=6)
    pygame.draw.rect(surface, DARK, (bar_x, bar_y, bar_w, 12), 2, border_radius=6)
    surface.blit(small.render("THE LOST VALLEY", True, DARK), (bar_x + 115, 42))

    if checkpoint_active:
        surface.blit(small.render("CHECKPOINT ACTIVE", True, (30, 120, 80)), (720, 22))


def draw_overlay(surface, title, subtitle, hint=None):
    shade = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    shade.fill((20, 30, 50, 175))
    surface.blit(shade, (0, 0))
    draw_text(surface, title, 72, CREAM, (480, 205))
    draw_text(surface, subtitle, 30, (255, 220, 145), (480, 270))
    if hint:
        draw_text(surface, hint, 23, (235, 240, 250), (480, 330))
