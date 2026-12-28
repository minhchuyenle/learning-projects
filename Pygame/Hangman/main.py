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



class Letter:
    def __init__(self, letter):
        self.letter = letter

    def draw(self, window):
        for i in range(26):
            col = i % 13
            x = BOX_START_X + col * (BOX_LENGTH + BOX_GAP)
            if i < 13:
                y = BOX_ROW_1_Y
            else:
                y = BOX_ROW_2_Y
    
            box = pygame.Rect(x, y, BOX_LENGTH, BOX_LENGTH)
            pygame.draw.rect(window, CREEM, box)
    
            letter_surface = LETTER_FONT.render(self.letter[i], 1, CHERRY)
    
            letter_rect = letter_surface.get_rect(center=box.center)
            window.blit(letter_surface, letter_rect)

class Word:
    def __init__(self, word):
        self.secret_word = word
        self.guessed_letter = []

    def draw(self, window):
        display_letters = [
            letter if letter in self.guessed_letter else "_" 
            for letter in self.secret_word
        ]
        
        str_secret_word = " ".join(display_letters)

        word_surface = WORD_FONT.render(str_secret_word, 1, BLACK)
        word_rect = word_surface.get_rect(center=window.get_rect().center)
        window.blit(word_surface, word_rect)



def draw(window, letters, word):
    window.fill(DARK_GREEN)

    letters.draw(window)
    word.draw(window)
        

    pygame.display.update()


def main():
    running = True
    clock = pygame.time.Clock()

    letters = Letter(LETTER)
    secrect_word = random.choice(WORD_LIST)
    word = Word(secrect_word)

    count = 10

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                break

        


        draw(WINDOW, letters, word)
        
    pygame.quit()


if __name__ == "__main__":
    main()