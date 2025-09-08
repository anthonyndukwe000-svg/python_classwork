#STAGE 3 PADLE+BALL GAME
import pygame
import sys

pygame.init()

#window
WIDTH,HEIGHT =600,400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('paddle game')

#clock
clock = pygame.time.Clock()

#ball setup
ball = pygame.Rect(300,200,20,20)
ball_speed_x = 4
ball_speed_y = 4

#paddle setup
paddle = pygame.Rect(WIDTH//2 - 50, HEIGHT - 20,100,10)
paddle_speed = 6

#font game over
font = pygame.font.SysFont(None, 48)

#Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
    #Move paddle
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle.right <WIDTH:
        paddle.x +=paddle_speed
        
        #move ball
    ball.x += ball_speed_x 
    ball.y += ball_speed_y

    if ball.left <= 0 or ball.right >=WIDTH:
       ball_speed_x = -ball_speed_x
    if ball.top <= 0:
       ball_speed_y = -ball_speed_y

    #ball hits paddle
    if ball.colliderect(paddle):
        ball_speed_y = -ball_speed_y
    
    #game over(ball hits bottom)
    if ball. bottom >= HEIGHT:
     screen.fill((0,0,0))
     text = font.render('GAME OVER', True, (255,0,0))
     screen.blit(text, (WIDTH//2 - 100, HEIGHT//2))
     pygame.display.flip()
     pygame.time.wait(2000) 
     pygame.quit()
     sys.exit()

    # draw
    screen.fill((0,0,0))
    pygame.draw.ellipse(screen, (255,0,0), ball)
    pygame.draw.rect(screen, (0,255,0), paddle)

     #Update screen
    pygame.display.flip()
    clock.tick(60)