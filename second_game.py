import pygame, sys, random
pygame.init()

#---Window setup---
WIDTH,HEIGHT = 600,400
CELL = 20
screen = pygame.display.set_mode((WIDTH,HEIGHT))
Clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# --- Snake & Food setup ---
snake = [(100, 100), (80, 100), (60, 100)] # starting snake body
direction = (CELL, 0) # moving right
food = (random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL))

# ---Game Loop---
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_UP and direction != (0, CELL): direction = (0, -CELL)
            if e.key == pygame.K_DOWN and direction != (0, -CELL): direction = (0, CELL)
            if e.key == pygame.K_LEFT and direction != (CELL, 0): direction = (-CELL, 0)
            if e.key == pygame.K_RIGHT and direction != (-CELL, 0): direction = (CELL, 0) 
            
    # Move snake
    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, head)
   
    # Check food
    if head == food:
        food = (random.randrange(0, WIDTH, CELL), random.randrange(0, HEIGHT, CELL))
    else:
        snake.pop()
        
    # Game Over (hit wall or self)
    if (head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT or head in snake[1:]):
        break
    
    # Draw
    screen.fill((0, 0, 0))
    for s in snake: pygame.draw.rect(screen, (0, 255, 0), (*s, CELL, CELL))
    pygame.draw.rect(screen, (255, 0, 0), (*food, CELL, CELL))
    score = font.render(f"Score: {len(snake)-3})", True, (255, 255, 255))
    screen.blit(score, (10, 10))
    pygame.display.flip()
    Clock.tick(10) # speed
    
# Game over message
msg = font.render("GAME 0VER! Press Q to Quit", True, (255, 255, 255))
screen.blit(msg, (WIDTH//2-150, HEIGHT//2))
pygame.display.flip()
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()
    if pygame.key.get_pressed()[pygame.K_q]:
        pygame.quit(); sys.exit()