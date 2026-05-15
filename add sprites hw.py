import pygame
import math

pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Adding more sprites")

clock = pygame.time.Clock()

DARK_BLUE = ('darkblue')
RED = ('red')
WHITE = ('white')
LIGHT_BLUE = ('lightblue')

rect_w, rect_h = 20, 10
rect_x, rect_y = 100, 100
rect_dx, rect_dy = 4, 3

circle_center = (WIDTH // 2, HEIGHT // 2)
circle_radius = 120
angle = 0
angle_speed = 0.03

square_size = 40
square_x = 0
square_y = HEIGHT - square_size - 10
square_dx = 5

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    rect_x += rect_dx
    rect_y += rect_dy

    if rect_x <= 0 or rect_x + rect_w >= WIDTH:
        rect_dx *= -1
    if rect_y <= 0 or rect_y + rect_h >= HEIGHT:
        rect_dy *= -1

    angle += angle_speed
    tri_x = circle_center[0] + math.cos(angle) * circle_radius
    tri_y = circle_center[1] + math.sin(angle) * circle_radius

    triangle_points = [
        (tri_x, tri_y - 15),
        (tri_x - 12, tri_y + 10),
        (tri_x + 12, tri_y + 10)
    ]
    square_x += square_dx
    if square_x <= 0 or square_x + square_size >= WIDTH:
        square_dx *= -1


    screen.fill(DARK_BLUE)


    pygame.draw.rect(screen, RED, (rect_x, rect_y, rect_w, rect_h))

    pygame.draw.polygon(screen, WHITE, triangle_points)

    pygame.draw.rect(screen, LIGHT_BLUE, (square_x, square_y, square_size, square_size))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
