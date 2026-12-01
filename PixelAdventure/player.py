import pygame
from settings import (
    GRAVITY, PLAYER_SPEED, PLAYER_JUMP,
    PLAYER_DASH_SPEED, PLAYER_DASH_FRAMES, PLAYER_DASH_COOLDOWN
)


class Player:
    def __init__(self, x, y):
        self.spawn_x = x
        self.rect = pygame.Rect(x, y, 34, 48)
        self.velocity_y = 0
        self.on_ground = False
        self.health = 3
        self.coins = 0
        self.invulnerable_timer = 0
        self.facing = 1
        self.jump_count = 0
        self.jump_was_down = False
        self.dash_timer = 0
        self.dash_cooldown = 0
        self.animation_timer = 0
        self.checkpoint_x = x

    def start_dash(self):
        if self.dash_cooldown == 0:
            self.dash_timer = PLAYER_DASH_FRAMES
            self.dash_cooldown = PLAYER_DASH_COOLDOWN

    def update(self, keys, platforms):
        self.animation_timer += 1
        jump_down = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
        jump_pressed = jump_down and not self.jump_was_down
        self.jump_was_down = jump_down

        if self.dash_cooldown > 0:
            self.dash_cooldown -= 1

        dx = 0
        if self.dash_timer > 0:
            dx = self.facing * PLAYER_DASH_SPEED
            self.dash_timer -= 1
        else:
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx -= PLAYER_SPEED
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx += PLAYER_SPEED
            if dx:
                self.facing = 1 if dx > 0 else -1

        if jump_pressed:
            if self.on_ground:
                self.velocity_y = PLAYER_JUMP
                self.on_ground = False
                self.jump_count = 1
            elif self.jump_count < 2:
                self.velocity_y = PLAYER_JUMP * 0.92
                self.jump_count = 2

        self.rect.x += dx
        for platform in platforms:
            if self.rect.colliderect(platform):
                if dx > 0:
                    self.rect.right = platform.left
                elif dx < 0:
                    self.rect.left = platform.right

        if self.dash_timer == 0:
            self.velocity_y += GRAVITY
        else:
            self.velocity_y *= 0.35

        self.rect.y += int(self.velocity_y)
        self.on_ground = False
        for platform in platforms:
            if self.rect.colliderect(platform):
                if self.velocity_y > 0:
                    self.rect.bottom = platform.top
                    self.velocity_y = 0
                    self.on_ground = True
                    self.jump_count = 0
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
            self.velocity_y = -5

    def draw(self, surface, camera_x):
        if self.invulnerable_timer > 0 and (self.invulnerable_timer // 6) % 2 == 0:
            return

        x = self.rect.x - camera_x
        y = self.rect.y
        bob = 0
        if self.on_ground and self.dash_timer == 0 and self.animation_timer % 24 < 12:
            bob = 1

        # Soft shadow
        pygame.draw.ellipse(surface, (65, 85, 90), (x - 2, y + 43, 38, 8))
        # Body and head
        pygame.draw.rect(surface, (238, 139, 65), (x + 4, y + 17 + bob, 26, 27), border_radius=8)
        pygame.draw.circle(surface, (255, 207, 153), (x + 17, y + 13 + bob), 15)
        # Eyes look in the direction of movement
        eye_offset = 2 if self.facing > 0 else -2
        pygame.draw.circle(surface, (45, 48, 65), (x + 12 + eye_offset, y + 12 + bob), 2)
        pygame.draw.circle(surface, (45, 48, 65), (x + 22 + eye_offset, y + 12 + bob), 2)
        pygame.draw.arc(surface, (120, 65, 55), (x + 12, y + 15 + bob, 11, 6), 0, 3.14, 2)
        # Boots
        pygame.draw.ellipse(surface, (70, 58, 88), (x, y + 40 + bob, 17, 8))
        pygame.draw.ellipse(surface, (70, 58, 88), (x + 18, y + 40 + bob, 17, 8))
        if self.dash_timer > 0:
            pygame.draw.circle(surface, (120, 220, 255), (x + 17 - self.facing * 18, y + 25), 7)
