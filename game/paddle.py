import pygame

class Paddle:
    def __init__(self, x, y, width=10, height=100, speed=500):
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed
        self.velocity = 0

    def move_up(self):
        self.velocity = -self.speed

    def move_down(self):
        self.velocity = self.speed

    def stop(self):
        self.velocity = 0

    def update(self, dt, screen_height):
        self.rect.y += int(self.velocity * dt)
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > screen_height:
            self.rect.bottom = screen_height

    def draw(self, surface, color):
        pygame.draw.rect(surface, color, self.rect, border_radius=5)
