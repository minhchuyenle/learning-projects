import pygame
import random

pygame.init()

# Set up
WIDTH, HEIGHT = 550, 600
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
FPS = 120

# Font
FINAL_FONT = pygame.font.SysFont("comicsans", HEIGHT // 10)
SCORE_FONT = pygame.font.SysFont("comicsans", HEIGHT // 25)

# Bird
BIRD_WIDTH, BIRD_HEIGHT = 40, 30
GRAVITY = 0.04
FLAP_STRENGTH = -2

# Wall
OUTLINE_THICKNESS = 2
GROUND_LINE = (HEIGHT * 9) // 10
WALL_WIDTH = 50
WALL_SPEED = 2
WALL_SPACING = 350

# Round
TOTAL_ROUND = 100

# Color
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)


def draw(bird, score, walls_top, walls_bottom):
    WINDOW.fill(BLACK)
    pygame.draw.line(WINDOW, WHITE, (0, GROUND_LINE), (WIDTH, GROUND_LINE), OUTLINE_THICKNESS)

    for top_wall, bottom_wall in zip(walls_top, walls_bottom):
        pygame.draw.rect(WINDOW, WHITE, top_wall)
        pygame.draw.rect(WINDOW, WHITE, bottom_wall)

    score_text = SCORE_FONT.render(f"Score: {score}", 1, GREEN)
    WINDOW.blit(score_text, (WIDTH // 20, HEIGHT // 20))

    pygame.draw.rect(WINDOW, RED, bird)

    pygame.display.update()

def main():
    running = True
    clock = pygame.time.Clock()

    bird = pygame.Rect(150, 250, BIRD_WIDTH, BIRD_HEIGHT)
    bird_velocity = 0

    walls_top = []
    walls_bottom = []

    for i in range(TOTAL_ROUND):
        wall_pos = WIDTH + i * WALL_SPACING
        wall_top_height = random.randint(50, HEIGHT * 3 // 5)
        wall_bottom_height = random.randint(50, HEIGHT // 4)

        walls_top.append(pygame.Rect(wall_pos, 0, WALL_WIDTH, wall_top_height))
        walls_bottom.append(pygame.Rect(wall_pos, GROUND_LINE-wall_bottom_height, 
                                        WALL_WIDTH, wall_bottom_height))

    score = 0
    hit = False

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    bird_velocity = FLAP_STRENGTH
                elif event.key == pygame.K_DOWN:
                    bird_velocity -= FLAP_STRENGTH / 4

        bird_velocity += GRAVITY
        bird.y += bird_velocity

        for top_wall, bottom_wall in zip(walls_top[:], walls_bottom[:]):
            top_wall.x -= WALL_SPEED
            bottom_wall.x -= WALL_SPEED

            # Shortcut of the below code
            if bird.colliderect(top_wall) or bird.colliderect(bottom_wall):
                hit = True
                break
            """
            if bird.x + BIRD_WIDTH >= top_wall.x and bird.x <= top_wall + WALL_WIDTH:
                if bird.y <= top_wall.height  or bird.y + BIRD_HEIGHT >= bottom_wall.y:
                    hit = True
                    break
            """

            if top_wall.right < bird.left <= top_wall.right + WALL_SPEED:
                score += 1

        if walls_top and walls_top[0].right < 0:
            walls_top.pop(0)
            walls_bottom.pop(0)

        if bird.y <= 0 or bird.bottom >= GROUND_LINE:
            hit = True

        draw(bird, score, walls_top, walls_bottom)

        if hit:
            pygame.time.delay(2000)
            lost_text = FINAL_FONT.render("You Lost!", 1, GREEN)
            WINDOW.blit(lost_text, lost_text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
            pygame.display.update()
            pygame.time.delay(5000)
            break

        if len(walls_top) <= 0:
            pygame.time.delay(2000)
            win_text = FINAL_FONT.render("You Win!", 1, GREEN)
            WINDOW.blit(win_text, win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
            pygame.display.update()
            pygame.time.delay(5000)         
            break

    pygame.quit()


if __name__ == "__main__":
    main()
