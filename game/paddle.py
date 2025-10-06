import pygame

class Paddle:
<<<<<<< HEAD
    def __init__(self, x, y, width=10, height=100, speed=500):
        self.rect = pygame.Rect(x, y, width, height)
        self.speed = speed
        self.velocity = 0
=======
    def __init__(self, x, y, width, height, speed=7):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed
>>>>>>> 9299041ec4886eaac5cc76f6128bf7e46a4e5f74

    def move_up(self):
        self.velocity = -self.speed

<<<<<<< HEAD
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
=======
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
>>>>>>> 9299041ec4886eaac5cc76f6128bf7e46a4e5f74
