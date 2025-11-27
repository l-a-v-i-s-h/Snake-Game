import pygame
import random
import time

# Initialize Pygame
pygame.init()

# Set up the display
width, height = 640, 480
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

# Define colors
black = pygame.Color(0, 0, 0)
white = pygame.Color(255, 255, 255)
red = pygame.Color(255, 0, 0)
green = pygame.Color(0, 255, 0)

# Set up the clock to control the game's frame rate
clock = pygame.time.Clock()

# Set up the initial positions and direction of the snake
snake_position = [100, 50]
snake_body = [[100, 50], [90, 50], [80, 50]]
snake_direction = "RIGHT"

# Set up the initial position of the food
food_position = [random.randrange(1, width // 10) * 10, random.randrange(1, height // 10) * 10]
food_spawned = True

# Set up the initial score
score = 0

# Set up the initial game speed and time delay
game_speed = 10
delay = 0.1

# Function to display the score on the screen
def show_score():
    font = pygame.font.Font(None, 30)
    score_text = font.render("Score: " + str(score), True, white)
    window.blit(score_text, [10, 10])

# Main game loop
game_over = False
start_time = time.time()
while not game_over:
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and snake_direction != "DOWN":
                snake_direction = "UP"
            elif event.key == pygame.K_s and snake_direction != "UP":
                snake_direction = "DOWN"
            elif event.key == pygame.K_a and snake_direction != "RIGHT":
                snake_direction = "LEFT"
            elif event.key == pygame.K_d and snake_direction != "LEFT":
                snake_direction = "RIGHT"

    # Calculate elapsed time
    elapsed_time = time.time() - start_time

    # Update snake position
    if elapsed_time > delay:
        if snake_direction == "UP":
            snake_position[1] -= 10
        elif snake_direction == "DOWN":
            snake_position[1] += 10
        elif snake_direction == "LEFT":
            snake_position[0] -= 10
        elif snake_direction == "RIGHT":
            snake_position[0] += 10

        # Increase snake's body length
        snake_body.insert(0, list(snake_position))
        if snake_position[0] == food_position[0] and snake_position[1] == food_position[1]:
            score += 1
            food_spawned = False
            delay -= 0.001
        else:
            snake_body.pop()

        # Spawn new food
        if not food_spawned:
            food_position = [random.randrange(1, width // 10) * 10, random.randrange(1, height // 10) * 10]
            food_spawned = True

        # Check if the snake hits the boundaries or itself
        if snake_position[0] < 0 or snake_position[0] > width - 10 or snake_position[1] < 0 or snake_position[1] > height - 10:
            game_over = True
        for block in snake_body[1:]:
            if snake_position[0] == block[0] and snake_position[1] == block[1]:
                game_over = True

        # Clear the window
        window.fill(black)

        # Draw the snake
        for block in snake_body:
            pygame.draw.rect(window, green, pygame.Rect(block[0], block[1], 10, 10))

        # Draw the food
        pygame.draw.rect(window, red, pygame.Rect(food_position[0], food_position[1], 10, 10))

        # Display the score
        show_score()

        # Refresh the display
        pygame.display.flip()

        # Control the game's frame rate
        clock.tick(game_speed)

# Quit Pygame
pygame.quit()
