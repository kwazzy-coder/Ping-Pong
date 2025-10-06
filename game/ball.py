import pygame
import math, random

class Ball:
    def __init__(self, x, y, radius=10, base_speed=380):
        self.x = float(x)
        self.y = float(y)
        self.radius = radius
        self.base_speed = base_speed
        self.reset(random.choice([-1, 1]))

    def reset(self, direction=1):
        self.x = 450
        self.y = 300
        angle = random.uniform(-0.4, 0.4)
        speed = self.base_speed
        self.vx = direction * speed * math.cos(angle)
        self.vy = speed * math.sin(angle)

    def rect(self):
        return pygame.Rect(int(self.x - self.radius), int(self.y - self.radius),
                           self.radius * 2, self.radius * 2)

    def update(self, dt, player, ai, screen_rect):
        self.x += self.vx * dt
        self.y += self.vy * dt

        # Wall bounce
        if self.y - self.radius <= 0 or self.y + self.radius >= screen_rect.height:
            self.vy = -self.vy

        # Paddle collision
        if self.rect().colliderect(player.rect) and self.vx < 0:
            self.x = player.rect.right + self.radius
            self.vx = -self.vx * 1.03
            offset = (self.y - player.rect.centery) / (player.rect.height / 2)
            self.vy += offset * 150
        elif self.rect().colliderect(ai.rect) and self.vx > 0:
            self.x = ai.rect.left - self.radius
            self.vx = -self.vx * 1.03
            offset = (self.y - ai.rect.centery) / (ai.rect.height / 2)
            self.vy += offset * 150

        # Scoring
        if self.x < 0:
            return "AI"
        elif self.x > screen_rect.width:
            return "PLAYER"

        return None

    def draw(self, surface, color):
        pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.radius)
