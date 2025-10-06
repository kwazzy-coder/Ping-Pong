import pygame
from .paddle import Paddle
from .ball import Ball

PLAYER_COLOR = (0, 255, 255)
AI_COLOR = (255, 0, 255)
BALL_COLOR = (255, 255, 255)
BG_COLOR = (15, 15, 30)

class GameEngine:
    def __init__(self, screen):
        self.screen = screen
        self.rect = screen.get_rect()
        self.width = self.rect.width
        self.height = self.rect.height

        self.player = Paddle(40, self.height//2 - 50)
        self.ai = Paddle(self.width - 50, self.height//2 - 50)
        self.ball = Ball(self.width//2, self.height//2)

        self.player_score = 0
        self.ai_score = 0
        self.target_score = 5
        self.state = "PLAYING"

        self.font_large = pygame.font.SysFont("consolas", 64)
        self.font_small = pygame.font.SysFont("consolas", 28)

    def reset_point(self, direction):
        self.ball.reset(direction)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                self.player.move_up()
            elif event.key == pygame.K_s:
                self.player.move_down()
            elif event.key == pygame.K_r and self.state == "GAMEOVER":
                self.__init__(self.screen)
            elif event.key == pygame.K_q:
                pygame.event.post(pygame.event.Event(pygame.QUIT))
        elif event.type == pygame.KEYUP:
            if event.key in (pygame.K_w, pygame.K_s):
                self.player.stop()

    def update_ai(self, dt):
        # Simple tracking AI
        target_y = self.ball.y
        if abs(target_y - self.ai.rect.centery) > 10:
            direction = 1 if target_y > self.ai.rect.centery else -1
            self.ai.rect.centery += int(direction * self.ai.speed * dt * 0.75)

    def update(self, dt):
        if self.state != "PLAYING":
            return

        self.player.update(dt, self.height)
        self.update_ai(dt)

        point = self.ball.update(dt, self.player, self.ai, self.rect)

        if point == "PLAYER":
            self.player_score += 1
            if self.player_score >= self.target_score:
                self.state = "GAMEOVER"
            else:
                self.reset_point(direction=-1)

        elif point == "AI":
            self.ai_score += 1
            if self.ai_score >= self.target_score:
                self.state = "GAMEOVER"
            else:
                self.reset_point(direction=1)

    def draw(self):
        self.screen.fill(BG_COLOR)

        # Draw midline
        pygame.draw.line(self.screen, (60, 60, 80),
                         (self.width // 2, 0), (self.width // 2, self.height), 2)

        # Draw entities
        self.player.draw(self.screen, PLAYER_COLOR)
        self.ai.draw(self.screen, AI_COLOR)
        self.ball.draw(self.screen, BALL_COLOR)

        # Score UI
        score_text = self.font_large.render(f"{self.player_score}   |   {self.ai_score}", True, (255, 255, 255))
        self.screen.blit(score_text, (self.width//2 - score_text.get_width()//2, 30))

        if self.state == "GAMEOVER":
            winner = "PLAYER" if self.player_score > self.ai_score else "AI"
            msg = self.font_large.render(f"{winner} WINS!", True, (255, 255, 100))
            self.screen.blit(msg, (self.width//2 - msg.get_width()//2, self.height//2 - 50))
            sub = self.font_small.render("Press R to Restart | Q to Quit", True, (200, 200, 200))
            self.screen.blit(sub, (self.width//2 - sub.get_width()//2, self.height//2 + 30))
