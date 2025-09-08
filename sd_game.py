# game 2
import pygame
import random
import sys

#---initialise pygame ---
pygame.init()

#--window setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('space defender')

# --- colours ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 60, 60)
GREEN = (60, 255, 60)
BLUE = (60, 60, 255)
YELLOW = (255, 255, 100)

# --- Clock for FPS ---
clock = pygame.time.Clock()
FPS = 60

# --- font ---
font = pygame.font.SysFont('Arial', 24)

# --- player setup ---
player_width, player_height = 50,30
player = pygame.Rect(WIDTH // 2 - player_width)
player_speed = 6

# ---bullet setup ---
bullet_width, bullet_height = 5, 15
bullets = [] # list to hold active bullets
bullet_speed = 7

# --- enemy setup ---
enemy_width, enemy_height = 40, 30
enemies = []
enemy_speed = 2
enemy_drop = 30 #how many enemies drop when hitting the egde

# Create enemies in a rows
rows, cols = 4, 8
for row in range(rows):
    for col in range(cols):
        x = 100 + col * (enemy_width + 20)
        y = 50 + row * (enemy_height + 20)
        enemies.append(pygame.rect(x, y, enemy_width, enemy_height))

# --- Score ---
score = 0

#--- Game over flag
game_over = False

# --- Main game loop ---
while True:
    screen.fill(BLACK)
    
    # --- Event handling ---
     for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Shooting bullet
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bullet=pygame.rect(player.centerx - bullet_width // 2,
                bullet.append(bullet)

      keys = pygame.key.get_preesed()
      if not game_over:
          if keys[pygame.K_LEFT] and paddle.left > 0:
             player.x -= player_speed
          if keys[pygame.K_RIGHT] and paddle.right <WIDTH:
             player.x +player_speed

     # --- update bullet ---
     if not game_over:
         for bullet in bullets[:]:
             bullet.y -= bullet_speed
             if bullet.boottom < 0:
                 bullets.remove(bullet)

     # ---update enemies ---
     if not game_over:
         move_down= False
         for enemy in enemies:
             enemy.x += enemy_speed
             for enemy
             move_down = True
    if move_down:
         enemy_speed = - enemy_speed
         for enemy in enemies:
             enemy.y += enemy_drop

 # ---check collisions ---
 if not game_over:
     for bullet in bullets[:]:
         for enemy in enemies[:]:
             if bullet.colliderect(enemy):
                 bullets.remove(bullet)
                 enemies.remove(enemy)
                 score += 10
                 break

# ---check for game over ---
if not game_over:
    for enemies in enemies
    for enemy.bottom >= HEIGHT - 50: # reached near player
       game_over = True

# --- Draw player ---
pygame.draw.rect(screen, BLUE, player)

# ---Draw bullets ---
for bullet in bullets:
    pygame.draw.rect(screen, YELLOW, bullet)

# ---Draw enemies ---
for enemy in enemies:
    pygame.draw.rect(screen, RED, enemy)

# ---Draw Game Over---
if game_over:
    game_text = font.render("GAME OVER - Press Q to Quit", True, GREEN)
    screen.blit(game_text, (WIDTH // 2 - 150, HEIGHT // 2))

    keys = pygame.key.get_pressed()
    if keys[pygame.K.q]:
        pygame.quit()
        sys.exit()

   # --- Update display ---
   pygame.display.flip()
   clock.tick(FPS)