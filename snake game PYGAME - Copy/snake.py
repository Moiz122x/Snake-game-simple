import pygame
import random
import math


# Initialize Pygame
pygame.init()

# Colors (RGB values)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BROWN = (139, 69, 19)


# Screen dimensions
WIDTH = 800
HEIGHT = 650    

# Block size (each segment of snake and food)
BLOCK_SIZE = 20

# Font for score and messages
FONT = pygame.font.SysFont(None, 35)

# Function to draw the snake
def draw_snake(snake_body):
    for i, block in enumerate(snake_body):
        if i == len(snake_body) - 1:  # Head
            pygame.draw.circle(screen, BROWN, (block[0] + BLOCK_SIZE // 2, block[1] + BLOCK_SIZE // 2), BLOCK_SIZE // 2)
            # Eyes
            eye_radius = 2
            pygame.draw.circle(screen, BLACK, (block[0] + BLOCK_SIZE // 3, block[1] + BLOCK_SIZE // 3), eye_radius)
            pygame.draw.circle(screen, BLACK, (block[0] + 2 * BLOCK_SIZE // 3, block[1] + BLOCK_SIZE // 3), eye_radius)
        else:  # Body
            pygame.draw.circle(screen, BROWN, (block[0] + BLOCK_SIZE // 2, block[1] + BLOCK_SIZE // 2), BLOCK_SIZE // 2)

# Function to display message (e.g., score or game over)
def message(msg, color, y_displace=0):
    text = FONT.render(msg, True, color)
    screen.blit(text, [WIDTH / 2 - text.get_width() / 2, HEIGHT / 2 + y_displace])

# Main game loop
def game_loop():
    game_over = False
    game_close = False

    # Initial snake position and body
    x = WIDTH / 2
    y = HEIGHT / 2
    x_change = 0
    y_change = 0
    snake_body = []
    snake_length = 1

    # Initial food position
    food_x = round(random.randrange(0, WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
    food_y = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE

    clock = pygame.time.Clock()
    fps = 15  # Speed of the game (lower = slower)

    while not game_over:
        while game_close:
            screen.fill(BLACK)
            message("Game Over! Press R to Restart or Q to Quit", RED, -50)
            message(f"Final Score: {snake_length - 1}", WHITE, 0)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    game_over = True
                    game_close = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_r:
                        game_loop()  # Restart the game

        # Handle events (key presses)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -BLOCK_SIZE
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = BLOCK_SIZE
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -BLOCK_SIZE
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = BLOCK_SIZE
                    x_change = 0

        # Check boundaries (wall collision)
        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        # Update snake position
        x += x_change
        y += y_change

        # Draw background
        screen.fill(BLACK)

        # Draw food
        pygame.draw.rect(screen, RED, [food_x, food_y, BLOCK_SIZE, BLOCK_SIZE])

        # Update snake body
        snake_head = [x, y]
        snake_body.append(snake_head)
        if len(snake_body) > snake_length:
            del snake_body[0]

        # Check self-collision
        for block in snake_body[:-1]:
            if block == snake_head:
                game_close = True

        # Draw snake
        draw_snake(snake_body)

        # Check if food is eaten
        if math.hypot(x - food_x, y - food_y) < BLOCK_SIZE:
            food_x = round(random.randrange(0, WIDTH - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            food_y = round(random.randrange(0, HEIGHT - BLOCK_SIZE) / BLOCK_SIZE) * BLOCK_SIZE
            snake_length += 1

        # Display score
        score_text = FONT.render(f"Score: {snake_length - 1}", True, WHITE)
        screen.blit(score_text, [10, 10])

        # Update display
        pygame.display.update()

        # Control game speed
        clock.tick(fps)

    pygame.quit()
    quit()

# Set up the screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Start the game
game_loop()