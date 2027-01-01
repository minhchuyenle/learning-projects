import pygame
import random

# Setup
pygame.init()
WIDTH, HEIGHT = 700, 500
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hangman")
FPS = 60

# Color
DARK_GREEN = (0, 100, 0)
CREEM = (255, 253, 208)
CHERRY = (255, 183, 197)
BLACK = (0, 0, 0)
DARK_ORANGE = (255, 140, 0)

# Font
LETTER_FONT = pygame.font.SysFont("comicsans", 30)
WORD_FONT = pygame.font.SysFont("comicsans", 50)
RESULT_FONT = pygame.font.SysFont("comicsans", 80)

# Letter
LETTER = ["A", "B", "C", "D", "E", "F", "G", "H", 
          "I", "J", "K", "L", "M", "N", "O", "P", 
          "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
BOX_GAP = 12
BOX_LENGTH = 40
BOX_START_X = (WIDTH - 13*BOX_LENGTH - 12*BOX_GAP)/2
BOX_ROW_1_Y = 20
BOX_ROW_2_Y = BOX_ROW_1_Y + BOX_LENGTH + 2*BOX_GAP
"""
MATH:
For symmetric, we have BOX_START_X + 13 * BOX_LENGTH + 12 * BOX_GAP + BOX_START_X = WIDTH
                       BOX_START_X = (WIDTH - 13*BOX_LENGTH - 12*BOX_GAP)/2
"""

# Word
WORD_LIST = []
with open("assets/words.txt", "r") as file:
    for line in file:
        WORD_LIST.append(line.strip().upper())
WORD_GAP = 10



def draw_initial_letter(letter_boxes):
    for i in range(len(LETTER)):
        col = i % (len(LETTER)/2)
        x = BOX_START_X + col * (BOX_LENGTH + BOX_GAP)
        if i < (len(LETTER)/2):
            y = BOX_ROW_1_Y
        else:
            y = BOX_ROW_2_Y
        letter_boxes[LETTER[i]] = {"x": x, "y": y, "state": True}


def draw_play_letter(letter_boxes):
    for name, value in letter_boxes.items():
        x = value["x"]
        y = value["y"]
        state = value["state"]
        if state:
            box = pygame.Rect(x, y, BOX_LENGTH, BOX_LENGTH)
            letter_surface = LETTER_FONT.render(name, 1, CHERRY)
            letter_rect = letter_surface.get_rect(center=box.center)
            pygame.draw.rect(WINDOW, CREEM, box)
            WINDOW.blit(letter_surface, letter_rect) 


def draw_penalty(penalty):
    penalty_text = WORD_FONT.render(f"penalty: {penalty}", 1, BLACK)
    WINDOW.blit(penalty_text, (20, HEIGHT*4/5))


def draw_secrect_word(str_secret_word):
    word_surface = WORD_FONT.render(str_secret_word, 1, BLACK)
    word_rect = word_surface.get_rect(center=WINDOW.get_rect().center)
    WINDOW.blit(word_surface, word_rect)


def main():
    running = True
    clock = pygame.time.Clock()

    letter_boxes = {}

    secret_word = random.choice(WORD_LIST)
    guessed_letter = []

    penalty = 0

    draw_initial_letter(letter_boxes)
  
    while running:
        clock.tick(FPS)
        WINDOW.fill(DARK_GREEN)

        display_letters = [
                            letter if letter in guessed_letter else "_" 
                            for letter in secret_word
                        ]
        str_secret_word = " ".join(display_letters)

        # Check result
        if penalty == 10:
            text = RESULT_FONT.render("YOU LOST", 1, DARK_ORANGE)
            WINDOW.blit(text, (WIDTH/2 - text.get_width()/2, HEIGHT//2 - text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(2000)
            break
        if "_" not in display_letters:
            text = RESULT_FONT.render("YOU WON", 1, DARK_ORANGE)
            WINDOW.blit(text, (WIDTH/2 - text.get_width()/2, HEIGHT//2 - text.get_height()/2))
            pygame.display.update()
            pygame.time.delay(2000)
            break

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if event.type == pygame.MOUSEBUTTONDOWN:
                click_x, click_y = event.pos
                for name, value in letter_boxes.items():
                    x = value["x"]
                    y = value["y"]
                    state = value["state"]

                    within_x = x <= click_x <= x + BOX_LENGTH
                    within_y = y <= click_y <= y + BOX_LENGTH

                    if within_x and within_y and state:
                        letter_boxes[name]["state"] = False
                        guessed_letter.append(name)
                        if name not in secret_word:
                            penalty += 1
                        break  
 
        draw_play_letter(letter_boxes)
        draw_penalty(penalty)
        draw_secrect_word(str_secret_word)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()


"""
A BETTER VERSION.2
"""