import pygame
import random
pygame.init()

# Set up
WIDTH, HEIGHT = 550, 600
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")
FPS = 120

# Font
LOSE_FONT = pygame.font.SysFont("comicsans", HEIGHT//10)
ROUND_FONT = pygame.font.SysFont("comicsans", HEIGHT//25)

# Bird
BIRD_WIDTH, BIRD_HEIGHT = 40, 30
GRAVITY = 0.05
FLAP_STRENGTH = -2

# Block
OUTLINE_THICKNESS = 2
GROUND_LINE = (HEIGHT*9)//10

# Color
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)


class Wall:
    def __init__(self, x, vel):
        self.x = x
        self.vel = vel

    def move(self, vel):
        self.x -= vel

    def draw(self, window):
        pass

def draw(bird, round):
    WINDOW.fill(BLACK)
    pygame.draw.line(WINDOW, WHITE, (0, GROUND_LINE), (WIDTH, GROUND_LINE), OUTLINE_THICKNESS)

    round_text = ROUND_FONT.render(f"Round: {round}", 1, WHITE)
    WINDOW.blit(round_text, (WIDTH//20, HEIGHT//20))

    pygame.draw.rect(WINDOW, RED, bird)

    pygame.display.update()

def main():
    running = True
    clock = pygame.time.Clock()

    bird = pygame.Rect(150, 250, BIRD_WIDTH, BIRD_HEIGHT)
    bird_velocity = 0
    round = 0
    hit = False

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    bird_velocity = FLAP_STRENGTH
                elif event.key == pygame.K_DOWN:
                    bird_velocity -= FLAP_STRENGTH / 4

        bird_velocity += GRAVITY
        bird.y += bird_velocity

        walls = Wall(random.randrange(WIDTH*2, WIDTH*10))
        


        if bird.y <= 0 or bird.y + BIRD_HEIGHT >= GROUND_LINE:
            hit = True
        '''
        if hit:
            pygame.time.delay(2000)
            lost_text = LOSE_FONT.render("You Lost!", 1, WHITE)
            WINDOW.blit(lost_text, (WIDTH/2 - lost_text.get_width()/2, 
                                    HEIGHT/2 - lost_text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(5000)
            break
        '''
        

        draw(bird, round)

    pygame.quit()


if __name__ == "__main__":
    main()
