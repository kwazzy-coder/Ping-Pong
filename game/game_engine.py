import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)
FONT_SIZE = 36

class GameEngine:
    def __init__(self, width, height, target_score=5, sounds=None):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.sounds = sounds or {}

        self.player = Paddle(10, height//2 - self.paddle_height//2, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 10 - self.paddle_width, height//2 - self.paddle_height//2, self.paddle_width, self.paddle_height)
        self.ball = Ball(width//2 - 10, height//2 - 10, 20, 20, width, height, speed=8)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.Font(None, FONT_SIZE)

        self.target_score = target_score
        self.game_over = False
        self.winner = None

    def handle_input(self, keys, screen_height):
        if keys[pygame.K_w]:
            self.player.move(-self.player.speed, screen_height)
        if keys[pygame.K_s]:
            self.player.move(self.player.speed, screen_height)

    def update(self):
        if self.game_over:
            return

        self.ai.auto_track(self.ball, self.height)

        event = self.ball.update(self.player, self.ai)
        if event == "paddle" and 'paddle' in self.sounds:
            self.sounds['paddle'].play()
        if event == "wall" and 'wall' in self.sounds:
            self.sounds['wall'].play()

        if self.ball.is_out_left():
            self.ai_score += 1
            if 'score' in self.sounds:
                self.sounds['score'].play()
            self.ball.reset(direction="right")
        elif self.ball.is_out_right():
            self.player_score += 1
            if 'score' in self.sounds:
                self.sounds['score'].play()
            self.ball.reset(direction="left")

        if self.player_score >= self.target_score:
            self.game_over = True
            self.winner = "Player"
        elif self.ai_score >= self.target_score:
            self.game_over = True
            self.winner = "AI"

    def render(self, screen):
        
        screen.fill((0,0,0))
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())

        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4 - player_text.get_width()//2, 20))
        screen.blit(ai_text, (self.width*3//4 - ai_text.get_width()//2, 20))

        if self.game_over:
            overlay = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
            overlay.fill((0,0,0,160))
            screen.blit(overlay, (0,0))
            large = pygame.font.Font(None, 72)
            text = large.render(f"{self.winner} Wins!", True, WHITE)
            screen.blit(text, (self.width//2 - text.get_width()//2, self.height//2 - 80))
            small = pygame.font.Font(None, 32)
            option = small.render("Press R to Replay | Q to Quit | 3 / 5 / 7 to change match length", True, WHITE)
            screen.blit(option, (self.width//2 - option.get_width()//2, self.height//2 + 10))

    def reset_match(self, best_of=None):
        if best_of:
            self.target_score = (best_of // 2) + 1
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.game_over = False
        self.winner = None
