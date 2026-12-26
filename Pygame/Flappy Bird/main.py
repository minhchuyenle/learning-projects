import pygame


# Set up
WIDTH, HEIGHT = 500, 500
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
FPS = 60

# Bird
BIRD_WIDTH, BIRD_HEIGHT = 40, 30
GRAVITY = 1
VELOCITY = 5

# Color
BLACK = (0, 0, 0)
RED = (255, 0, 0)


def draw(bird):
    WINDOW.fill(BLACK)

    pygame.draw.rect(WINDOW, RED, bird)

    pygame.display.update()

def main():
    running = True
    clock = pygame.time.Clock()

    bird = pygame.Rect(100, 250, BIRD_WIDTH, BIRD_HEIGHT)

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            bird.y -= VELOCITY
        elif keys[pygame.K_s]:
            bird.y += VELOCITY

        bird.y += GRAVITY


        draw(bird)

    pygame.quit()


if __name__ == "__main__":
    main()
