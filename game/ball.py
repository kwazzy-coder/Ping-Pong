# game/ball.py
import pygame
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
