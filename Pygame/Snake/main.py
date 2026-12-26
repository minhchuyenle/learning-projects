import pygame
import random
pygame.init()


# Set Up
WIDTH, HEIGHT = 480, 480
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")
FPS = 60

# Grid 
GRID_WIDTH, GRID_HEIGHT = 30, 30

# Snake
VELOCITY = 10

# Color
LIGHT_GREEN = (170, 215, 81)
DARK_GREEN = (162, 209, 73)
LIGHT_BLUE = (78, 124, 246)

'''
def Snake():
    initial_x = random.randint(5*GRID_WIDTH, WIDTH - 5*GRID_WIDTH, GRID_WIDTH)
    initial_y = random.randint(5*GRID_HEIGHT, HEIGHT - 5*GRID_HEIGHT, GRID_HEIGHT)
    initial_direction = random.choices("left", "right", "up", "down")
'''

class Snake():
    def __init__(self, initial_x, initial_y, initial_direction):
        self.initial_x = initial_x
        self.initial_y = initial_y
        self.initial_direction = initial_direction

    def move():
        pass


def draw_grid(window):
    for row in range(0, WIDTH//GRID_WIDTH):
        for col in range(0, HEIGHT//GRID_HEIGHT):
            if (row % 2 == 1 and col % 2 == 0) or \
                (row % 2 == 0 and col % 2 == 1):
                continue
            pygame.draw.rect(window, DARK_GREEN, 
                             (col * GRID_WIDTH, row * GRID_HEIGHT, GRID_WIDTH, GRID_HEIGHT))


def draw(window):
    window.fill(LIGHT_GREEN)
    draw_grid(window)

    pygame.display.update()


def main():
    running = True
    clock = pygame.time.Clock()

    while running:
        clock.tick(FPS)

        initial_x = random.randint(5*GRID_WIDTH, WIDTH - 5*GRID_WIDTH, GRID_WIDTH)
        initial_y = random.randint(5*GRID_HEIGHT, HEIGHT - 5*GRID_HEIGHT, GRID_HEIGHT)
        initial_direction = random.choices("left", "right", "up", "down")


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        draw(WINDOW)

    pygame.quit()


if __name__ == "__main__":
    main()
