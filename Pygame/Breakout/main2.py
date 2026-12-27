import pygame
import random

pygame.init()

# Set up
WIDTH, HEIGHT = 600, 500
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Breakout")
FPS = 60

# Color
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)

# Font
FONT = pygame.font.SysFont("comicsans", 50)

# Sound
GAME_OVER_SOUND = pygame.mixer.Sound("assets/game-over.wav")
GAME_OVER_SOUND.set_volume(0.7)
COLLIDE_BRICK_SOUND = pygame.mixer.Sound("assets/collide-brick.wav")
COLLIDE_BRICK_SOUND.set_volume(0.2)
COLLIDE_PADDLE_SOUND = pygame.mixer.Sound("assets/collide-paddle.wav")
COLLIDE_PADDLE_SOUND.set_volume(0.2)
COLLIDE_WALL_SOUND = pygame.mixer.Sound("assets/collide-wall.wav")

# Paddle
PADDLE_WIDTH, PADDLE_HEIGHT = 20, 80
PADDLE_VELOCITY = 2

# Ball
BALL_RADIUS = 8
BALL_VELOCITY_X = 3
BALL_VELOCITY_Y = 2

# Brick
NUMBER_BRICK_COL = 10
BRICK_GAP = 10
BRICK_WIDTH, BRICK_HEIGHT = 40, (HEIGHT - BRICK_GAP)//NUMBER_BRICK_COL - BRICK_GAP
"""
MATH: 
let y be the number of bricks in one column.
for symmetric, we have BRICK_HEIGHT * y + BRICK_GAP * (y + 1) = HEIGHT
                       y * (BRICK_HEIGHT + BRICK_GAP) = HEIGHT - BRICK_GAP
Let BRICK_GAP = y = 10
"""


class Paddle:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.velocity = PADDLE_VELOCITY

    def draw_paddle(self, window):
        pygame.draw.rect(window, WHITE, (self.x, self.y, self.width, self.height))

    def handle_move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and self.y - self.velocity >= 0:
            self.y -= self.velocity
        elif keys[pygame.K_DOWN] and self.y + self.velocity + self.height <= HEIGHT:
            self.y += self.velocity

class Ball:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.x_vel = BALL_VELOCITY_X
        self.y_vel = 0

    def draw_ball(self, window):
        pygame.draw.circle(window, WHITE, (self.x, self.y), self.radius)

    def move(self):
        self.x += self.x_vel
        self.y += self.y_vel

        if self.y + self.radius >= HEIGHT and self.y_vel > 0:
            self.y_vel *= -1
            COLLIDE_WALL_SOUND.play()        
        elif self.y - self.radius <= 0 and self.y_vel < 0:
            self.y_vel *= -1
            COLLIDE_WALL_SOUND.play()   

        if self.x - self.radius <= 0 and self.x_vel < 0:
            self.x_vel *= -1
            COLLIDE_WALL_SOUND.play()   


class Brick:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colors = []

    def draw_brick(self):
        pygame.draw.rect(WINDOW, WHITE, (self.x, self.y, self.width, self.height))


def handle_collision_paddle(ball, paddle):
    within_x = (ball.x <= paddle.x and \
                ball.x + ball.radius >= paddle.x)
    within_y = (ball.y + ball.radius >= paddle.y and \
                ball.y - ball.radius <= paddle.y + paddle.height)

    if within_y and within_x:
        ball.x_vel *= -1

        middle_y = paddle.y + paddle.height/2
        difference_in_y = abs((middle_y - ball.y)/(paddle.height/2))
        y_vel = difference_in_y * BALL_VELOCITY_Y
        if ball.y_vel <= 0:
            ball.y_vel = -1 * y_vel
        else:
            ball.y_vel = y_vel

        COLLIDE_PADDLE_SOUND.play()


def check_collision_brick(ball, brick):
    within_y = (brick.y <= ball.y + ball.radius and \
                ball.y - ball.radius <= brick.y + brick.height)
    within_x = (ball.x + ball.radius >= brick.x and \
                ball.x - ball.radius <= brick.x + brick.width)

    return within_x and within_y


def handle_collision_brick(hit_bricks, bricks, ball):
    for brick in bricks:
        if check_collision_brick(ball, brick):
            hit_bricks.append(brick)

    for brick in hit_bricks:
        bricks.remove(brick)

    if hit_bricks:
        brick = hit_bricks[0]

        ball.x_vel *= -1

        middle_y = brick.y + brick.height/2
        difference_in_y = abs((middle_y - ball.y)/(brick.height/2))
        y_vel = difference_in_y * BALL_VELOCITY_Y
        if ball.y_vel <= 0:
            ball.y_vel = -1 * y_vel
        else:
            ball.y_vel = y_vel

        COLLIDE_BRICK_SOUND.play()


def result(ball, bricks):
    if not bricks:
        return "win"

    if ball.x - ball.radius > WIDTH:
        return "lost"


def show_result(message):
    text = FONT.render(message, 1, GREEN)
    WINDOW.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
    GAME_OVER_SOUND.play()
    pygame.display.update()
    pygame.time.delay(2000)


def draw(window, paddle, ball, bricks):
    window.fill(BLACK)

    paddle.draw_paddle(window)
    ball.draw_ball(window)
    for brick in bricks:
        brick.draw_brick()

    pygame.display.update()


def main():
    running = True
    clock = pygame.time.Clock()

    paddle = Paddle(WIDTH - PADDLE_WIDTH*2, HEIGHT//2 - PADDLE_HEIGHT//2, PADDLE_WIDTH, PADDLE_HEIGHT)
    ball = Ball(WIDTH//2 , HEIGHT//2, BALL_RADIUS)
    
    bricks = []
    
    for x in range(BRICK_GAP, WIDTH//2 - BRICK_WIDTH, BRICK_WIDTH + BRICK_GAP):
        for y in range(BRICK_GAP, HEIGHT, BRICK_HEIGHT + BRICK_GAP):
            if y + BRICK_HEIGHT + BRICK_GAP <= HEIGHT:
                bricks.append(Brick(x, y, BRICK_WIDTH, BRICK_HEIGHT))

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        paddle.handle_move()

        ball.move()
        handle_collision_paddle(ball, paddle)

        hit_bricks = []
        handle_collision_brick(hit_bricks, bricks, ball)
        
        draw(WINDOW, paddle, ball, bricks)

        game_result = result(ball, bricks)
        if game_result == "win":
            show_result("You Win!")
            break

        elif game_result == "lost":
            show_result("You Lost!")
            break


    pygame.quit()


if __name__ == "__main__":
    main()