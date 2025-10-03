import pygame

class Paddle:
    def __init__(self, x, y, width, height, speed=7):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed

    def move(self, dy, screen_height):
        self.y += dy
        self.y = max(0, min(self.y, screen_height - self.height))

    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)

    def auto_track(self, ball, screen_height):
        target = ball.y + ball.height / 2
        center = self.y + self.height / 2
        if abs(target - center) > 10:
            if target < center:
                self.move(-self.speed, screen_height)
            else:
                self.move(self.speed, screen_height)
