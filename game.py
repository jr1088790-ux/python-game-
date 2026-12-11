import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen Settings
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game 🐍")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Snake Settings
BLOCK = 20
snake = [(100, 100), (80, 100), (60, 100)]

dx = BLOCK
dy = 0

# Food
food = (
    random.randrange(0, WIDTH, BLOCK),
    random.randrange(0, HEIGHT, BLOCK)
)

# Score
score = 0
font = pygame.font.SysFont(None, 30)

clock = pygame.time.Clock()

# Game Loop
running = True
game_over = False

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and dy == 0:
                dx = 0
                dy = -BLOCK

            elif event.key == pygame.K_DOWN and dy == 0:
                dx = 0
                dy = BLOCK

            elif event.key == pygame.K_LEFT and dx == 0:
                dx = -BLOCK
                dy = 0

            elif event.key == pygame.K_RIGHT and dx == 0:
                dx = BLOCK
                dy = 0

    if not game_over:

        # Move Snake
        head = (snake[0][0] + dx, snake[0][1] + dy)
        snake.insert(0, head)

        # Eat Food
        if head == food:
            score += 10

            food = (
                random.randrange(0, WIDTH, BLOCK),
                random.randrange(0, HEIGHT, BLOCK)
            )
        else:
            snake.pop()

        # Wall Collision
        if (head[0] < 0 or head[0] >= WIDTH or
            head[1] < 0 or head[1] >= HEIGHT):
            game_over = True

        # Self Collision
        elif head in snake[1:]:
            game_over = True

    # Draw Background
    screen.fill(BLACK)

    # Draw Snake
    for part in snake:
        pygame.draw.rect(
            screen, GREEN,
            (part[0], part[1], BLOCK, BLOCK)
        )

    # Draw Food
    pygame.draw.rect(
        screen, RED,
        (food[0], food[1], BLOCK, BLOCK)
    )

    # Display Score
    score_text = font.render(
        f"Score: {score}", True, WHITE
    )
    screen.blit(score_text, (10, 10))

    # Game Over
    if game_over:
        text = font.render("GAME OVER!", True, RED)
        screen.blit(text, (220, 170))

        restart = font.render(
            "Close window to exit", True, WHITE
        )
        screen.blit(restart, (150, 200))

    pygame.display.update()

    clock.tick(10)

pygame.quit()
sys.exit()