import pygame
import random
import sys

pygame.init()

LIGHT_BLUE = (204, 255, 255)
GREEN = (204, 255, 204)
YELLOW = (255, 255, 153)
DARK_BLUE = (153, 204, 255)
PURPLE = (204, 153, 255)
CRIMSON = (162, 0, 37)
ORANGE_1 = (255, 153, 0)
ORANGE_2 = (255, 102, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

COLOURS = [
    LIGHT_BLUE, GREEN, YELLOW, DARK_BLUE, PURPLE, CRIMSON, ORANGE_1, ORANGE_2
]
current_colour = WHITE

WIDTH = 400
HEIGHT = 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing colour changing ball")

RADIUS = 10

circle_x = WIDTH // 2
circle_y = HEIGHT // 2

speed_x = 0
speed_y = 0
initial_speed = 3 

START_MOVE_BALL = pygame.USEREVENT + 1
pygame.time.set_timer(START_MOVE_BALL, 5000) 

running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == START_MOVE_BALL:
            speed_x = random.choice([-initial_speed, initial_speed])
            speed_y = random.choice([-initial_speed, initial_speed])
            current_color = random.choice(COLOURS)

    circle_x += speed_x
    circle_y += speed_y

    if circle_x - RADIUS <= 0 or circle_x + RADIUS >= WIDTH:
        speed_x *= -1
        current_colour = random.choice(COLOURS)
        if circle_x - RADIUS <= 0:
            circle_x = RADIUS
        else:
            circle_x = WIDTH - RADIUS

    if circle_y - RADIUS <= 0 or circle_y + RADIUS >= HEIGHT:
        speed_y *= -1
        current_colour = random.choice(COLOURS)
        if circle_y - RADIUS <= 0:
            circle_y = RADIUS
        else:
            circle_y = HEIGHT - RADIUS

    screen.fill(BLACK)
    pygame.draw.circle(screen, current_colour, (int(circle_x), int(circle_y)), RADIUS)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()
