# game/ball.py
import pygame
<<<<<<< HEAD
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
=======
import random
import math

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height, speed=7):
        self.original_x = x
        self.original_y = y
        self.x = float(x)
        self.y = float(y)
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.speed = speed
        self.reset()

    def reset(self, direction=None):
        self.x = float(self.original_x)
        self.y = float(self.original_y)
        angle = random.uniform(-0.5, 0.5)  
        dir_x = 1 if random.choice([True, False]) else -1
        if direction is not None:
            dir_x = 1 if direction == "right" else -1
        self.vx = dir_x * self.speed
        self.vy = self.speed * angle

    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)

    def update(self, player, ai):
        """
        Move the ball in small steps proportional to velocity magnitude to avoid
        tunneling through thin paddles when speed is high.
        """
        steps = int(max(1, math.ceil(max(abs(self.vx), abs(self.vy)))))
        dx_step = self.vx / steps
        dy_step = self.vy / steps

        for _ in range(steps):
            self.x += dx_step
            self.y += dy_step

            if self.y <= 0:
                self.y = 0
                self.vy *= -1
                return "wall"
            if self.y + self.height >= self.screen_height:
                self.y = self.screen_height - self.height
                self.vy *= -1
                return "wall"

        
            brect = self.rect()
            pre_vx = self.vx

            if brect.colliderect(player.rect()):
                self.x = player.x + player.width
                self.vx = abs(self.vx)  
                offset = (self.y + self.height/2) - (player.y + player.height/2)
                self.vy += offset * 0.03
                return "paddle"

            if brect.colliderect(ai.rect()):
                self.x = ai.x - self.width
                self.vx = -abs(self.vx) 
                offset = (self.y + self.height/2) - (ai.y + ai.height/2)
                self.vy += offset * 0.03
                return "paddle"

        return None

    def is_out_left(self):
        return self.x + self.width < 0

    def is_out_right(self):
        return self.x > self.screen_width
>>>>>>> 9299041ec4886eaac5cc76f6128bf7e46a4e5f74
