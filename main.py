import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hangman Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (245, 0, 225)
BLUE = (0, 200, 255)

# Fonts
FONT = pygame.font.SysFont("courier", 40)
LARGE_FONT = pygame.font.SysFont("courier", 40)

#Welcome
def display_message(message):
    screen.fill(WHITE)
    text = LARGE_FONT.render(message, True, RED)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2))
    pygame.display.update()
    pygame.time.delay(3000)

display_message("WELCOME TO HANGMAN!")


# Game variables
words = ["PAPAYA", "JIGSAW", "GALAXY", "BEEKEEPER", "DISAPPOINTMENT","OCTOPUS","BUMBLEBEE","PLATYPUS","RHYTHM","GRUESOME","WOMBAT","ENCHANTING","CAROUSEL","NARWHAL","IGUANA","CHANDELIER","SPIDERWEB","INCHWORM","FIZZLE","JELLYFISH","MARSHMALLOW","INDUSTRY","LABRADOR","SARCASTIC"]
word = random.choice(words)
guessed = []
hangman_status = 4
display_word = ""

# Button variables
RADIUS = 20
GAP = 15
letters = []
start_x = round((WIDTH - (RADIUS * 2 + GAP) * 13) / 2)
start_y = 450
A = 65  # ASCII value of 'A'

for i in range(26):
    x = start_x + GAP * 2 + ((RADIUS * 2 + GAP) * (i % 13))
    y = start_y + ((i // 13) * (GAP + RADIUS * 2))
    letters.append([x, y, chr(A + i), True])

# Function to draw the game
def draw():
    global display_word
    screen.fill(WHITE)

    # Draw title
    text = LARGE_FONT.render("HANGMAN", True, BLACK)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 20))

    # Draw word
    display_word = ""
    for letter in word:
        if letter in guessed:
            display_word += letter + " "
        else:
            display_word += "_ "
    text = FONT.render(display_word, True, BLACK)
    screen.blit(text, (400, 200))

    # Draw buttons
    for letter in letters:
        x, y, char, visible = letter
        if visible:
            pygame.draw.circle(screen, BLUE, (x, y), RADIUS, 3)
            text = FONT.render(char, True, BLACK)
            screen.blit(text, (x - text.get_width() // 2, y - text.get_height() // 2))

    # Draw hangman
    if hangman_status >= 1:
        pygame.draw.line(screen, BLACK, (150, 400), (300, 400), 5)  # Base
    if hangman_status >= 2:
        pygame.draw.line(screen, BLACK, (225, 400), (225, 100), 5)  # Pole
    if hangman_status >= 3:
        pygame.draw.line(screen, BLACK, (225, 100), (350, 100), 5)  # Beam
    if hangman_status >= 4:
        pygame.draw.line(screen, BLACK, (350, 100), (350, 150), 5)  # Rope
    if hangman_status >= 5:
        pygame.draw.circle(screen, BLACK, (350, 180), 30, 5)  # Head
    if hangman_status >= 6:
        pygame.draw.line(screen, BLACK, (350, 210), (350, 300), 5)  # Body
    if hangman_status >= 7:
        pygame.draw.line(screen, BLACK, (350, 230), (300, 270), 5)  # Left arm
    if hangman_status >= 8:
        pygame.draw.line(screen, BLACK, (350, 230), (400, 270), 5)  # Right arm
    if hangman_status >= 9:
        pygame.draw.line(screen, BLACK, (350, 300), (300, 340), 5)  # Left leg
    if hangman_status >= 10:
        pygame.draw.line(screen, BLACK, (350, 300), (400, 340), 5)  # Right leg

    pygame.display.update()

# Function to display a message
def display_message(message):
    screen.fill(WHITE)
    text = LARGE_FONT.render(message, True, RED)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2))
    pygame.display.update()
    pygame.time.delay(3000)

# Main game loop
def main():
    global hangman_status

    clock = pygame.time.Clock()
    run = True

    while run:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                m_x, m_y = pygame.mouse.get_pos()
                for letter in letters:
                    x, y, char, visible = letter
                    if visible:
                        distance = ((x - m_x) ** 2 + (y - m_y) ** 2) ** 0.5
                        if distance < RADIUS:
                            letter[3] = False
                            guessed.append(char)
                            if char not in word:
                                hangman_status += 1

        draw()

        # Check for win
        if "_" not in display_word:
            display_message("YOU WON!")
            break

        # Check for loss
        if hangman_status == 10: # Changed from 6 to 10 for the new drawing stages
            display_message(f"YOU LOST! The word was {word}")
            break

# Run the game
main()