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

# Font
LETTER_FONT = pygame.font.SysFont("comicsans", 30)
WORD_FONT = pygame.font.SysFont("comicsans", 50)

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
        if line.strip().upper():
            WORD_LIST.append(line)
WORD_GAP = 10



def draw_letter(window, boxes):
    for name, value in boxes.items():
        x = value["x"]
        y = value["y"]
        state = value["state"]
        if state:
            box = pygame.Rect(x, y, BOX_LENGTH, BOX_LENGTH)
            letter_surface = LETTER_FONT.render(name, 1, CHERRY)

            letter_rect = letter_surface.get_rect(center=box.center)
            pygame.draw.rect(window, CREEM, box)
            window.blit(letter_surface, letter_rect)
            pygame.display.update()

def draw_word(window, guessed_letter, secret_word):
    display_letters = [
        letter if letter in guessed_letter else "_" 
        for letter in secret_word
    ]
    
    str_secret_word = " ".join(display_letters)

    word_surface = WORD_FONT.render(str_secret_word, 1, BLACK)
    word_rect = word_surface.get_rect(center=window.get_rect().center)
    window.blit(word_surface, word_rect)
    pygame.display.update()



def draw(window):
    window.fill(DARK_GREEN)
        
    pygame.display.update()


def main():
    running = True
    clock = pygame.time.Clock()

    boxes = {}
    secret_word = random.choice(WORD_LIST)
    guessed_word = []
    for i in range(26):
        col = i % 13
        x = BOX_START_X + col * (BOX_LENGTH + BOX_GAP)
        if i < 13:
            y = BOX_ROW_1_Y
        else:
            y = BOX_ROW_2_Y

        boxes[LETTER[i]] = {"x": x, "y": y, "state": True}
        

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    for name, value in boxes.items():
                        if value["state"]:
                            boxes[name]["state"] = False
                            break

        draw(WINDOW)
        draw_word(WINDOW, guessed_word, secret_word)
        draw_letter(WINDOW, boxes)

        
    pygame.quit()


if __name__ == "__main__":
    main()