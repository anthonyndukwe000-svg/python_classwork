#GAME1

import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Set screen dimensions
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Blaster")

# Set frame rate
clock = pygame.time.Clock()
FPS = 60

# Colors
WHITE = (255, 255, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)
YELLOW = (255, 255, 0)
BLACK = (0, 0, 0)

# Game Variables
score = 0
enemy_spawn_rate = 30  # Lower = faster spawn
level = 1

# Font
font = pygame.font.SysFont("arial", 24)

# --- Classes ---

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((50, 40))
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 20
        self.speed = 5

    def update(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < WIDTH:
            self.rect.x += self.speed
        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.bottom < HEIGHT:
            self.rect.y += self.speed

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((5, 10))
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed = -10

    def update(self):
        self.rect.y += self.speed
        if self.rect.bottom < 0:
            self.kill()

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 30))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - self.rect.width)
        self.rect.y = random.randint(-100, -40)
        self.speedy = random.randint(2, 6)

    def update(self):
        self.rect.y += self.speedy
        if self.rect.top > HEIGHT:
            self.kill()

# --- Sprite Groups ---
player = Player()
player_group = pygame.sprite.Group()
player_group.add(player)

bullets = pygame.sprite.Group()
enemies = pygame.sprite.Group()

# --- Main Game Loop ---
running = True
frame_count = 0

while running:
    clock.tick(FPS)
    frame_count += 1

    # Handle Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Fire bullet
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet = Bullet(player.rect.centerx, player.rect.top)
                bullets.add(bullet)

    # Update player movement
    keys = pygame.key.get_pressed()
    player.update(keys)

    # Update game objects
    bullets.update()
    enemies.update()

    # Spawn enemies periodically
    if frame_count % enemy_spawn_rate == 0:
        enemy = Enemy()
        enemies.add(enemy)

    # Bullet-enemy collisions
    hits = pygame.sprite.groupcollide(enemies, bullets, True, True)
    score += len(hits) * 10

    # Increase difficulty
    if score > level * 100:
        level += 1
        if enemy_spawn_rate > 10:
            enemy_spawn_rate -= 2

    # Check if player hits an enemy
    if pygame.sprite.spritecollideany(player, enemies):
        running = False  # Game Over

    # Draw everything
    screen.fill(BLACK)
    player_group.draw(screen)
    bullets.draw(screen)
    enemies.draw(screen)

    # Draw score
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

# Quit game
pygame.quit()
