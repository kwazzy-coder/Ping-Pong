import pygame
from .paddle import Paddle
from .ball import Ball

<<<<<<< HEAD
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
=======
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
>>>>>>> 9299041ec4886eaac5cc76f6128bf7e46a4e5f74

        elif point == "AI":
            self.ai_score += 1
            if self.ai_score >= self.target_score:
                self.state = "GAMEOVER"
            else:
                self.reset_point(direction=1)

<<<<<<< HEAD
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
=======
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
>>>>>>> 9299041ec4886eaac5cc76f6128bf7e46a4e5f74
