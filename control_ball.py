import pygame
import sys

# 1. Initialize Pygame
pygame.init()

# 2. Define Colors
# At least 10 different colors for the shape
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
# A non-black background color
BACKGROUND_COLOR = (220, 220, 220) # Light Gray

# 3. Set up the display
SCREEN_WIDTH = 500
SCREEN_HEIGHT = 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Movable Color-Changing Shape")

# 4. Define the shape (a rectangle in this case)
SHAPE_WIDTH = 30
SHAPE_HEIGHT = 30
shape_x = (SCREEN_WIDTH // 2) - (SHAPE_WIDTH // 2) # Start in the middle
shape_y = (SCREEN_HEIGHT // 2) - (SHAPE_HEIGHT // 2)

shape_color = WHITE # Default color
shape_speed = 5

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            # Handle color changes with R, B, G, W keys
            if event.key == pygame.K_r:
                shape_color = RED
            elif event.key == pygame.K_b:
                shape_color = BLUE
            elif event.key == pygame.K_g:
                shape_color = GREEN
            elif event.key == pygame.K_w:
                shape_color = WHITE
            # Handle quit with Q key
            elif event.key == pygame.K_q:
                running = False

    # 5. Handle continuous movement with pressed keys
    # Get all currently pressed keys
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        shape_x -= shape_speed
    if keys[pygame.K_RIGHT]:
        shape_x += shape_speed
    if keys[pygame.K_UP]:
        shape_y -= shape_speed
    if keys[pygame.K_DOWN]:
        shape_y += shape_speed

    # 6. Constrain the shape within window borders
    # Left boundary
    if shape_x < 0:
        shape_x = 0
    # Right boundary
    if shape_x + SHAPE_WIDTH > SCREEN_WIDTH:
        shape_x = SCREEN_WIDTH - SHAPE_WIDTH
    # Top boundary
    if shape_y < 0:
        shape_y = 0
    # Bottom boundary
    if shape_y + SHAPE_HEIGHT > SCREEN_HEIGHT:
        shape_y = SCREEN_HEIGHT - SHAPE_HEIGHT

    # 7. Drawing
    screen.fill(BACKGROUND_COLOR) # Fill the screen with non-black background

    # Draw the shape at its current position
    pygame.draw.rect(screen, shape_color, (shape_x, shape_y, SHAPE_WIDTH, SHAPE_HEIGHT))

    # 8. Update the display
    pygame.display.flip()

    # 9. Cap the frame rate
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()