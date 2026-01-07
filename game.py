import pygame
import random

pygame.init()

WIDTH, HEIGHT = 400, 400
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

snake = [(200, 200)]
direction = (10, 0)
food = (random.randrange(0, 390, 10), random.randrange(0, 390, 10))
clock = pygame.time.Clock()

run = True
while run:
    clock.tick(10)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        direction = (0, -10)
    if keys[pygame.K_DOWN]:
        direction = (0, 10)
    if keys[pygame.K_LEFT]:
        direction = (-10, 0)
    if keys[pygame.K_RIGHT]:
        direction = (10, 0)

    head = (snake[0][0] + direction[0], snake[0][1] + direction[1])
    snake.insert(0, head)

    if head == food:
        food = (random.randrange(0, 390, 10), random.randrange(0, 390, 10))
    else:
        snake.pop()

    win.fill((0, 0, 0))
    for part in snake:
        pygame.draw.rect(win, (0, 255, 0), (*part, 10, 10))
    pygame.draw.rect(win, (255, 0, 0), (*food, 10, 10))
    pygame.display.update()

pygame.quit()
