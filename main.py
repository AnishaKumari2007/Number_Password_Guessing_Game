import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen setup
WIDTH = 900
HEIGHT = 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Number Password Guessing Game")

# Colors
BG_COLOR = (12, 12, 25)
CARD_COLOR = (24, 28, 48)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 170)
YELLOW = (255, 200, 0)
RED = (255, 80, 80)
GRAY = (180, 190, 210)

# Fonts
title_font = pygame.font.SysFont("Bahnschrift", 35, bold=True)
text_font = pygame.font.SysFont("Seogoe UI", 30)
box_font = pygame.font.SysFont("Consolas", 45, bold=True)
small_font = pygame.font.SysFont("Segoe UI", 23)

# Secret password (5 digits)
secret_password = "".join([str(random.randint(0, 9)) for _ in range(5)])

# Game variables
current_guess = ""
guesses = []         # stores all guesses
feedbacks = []       # stores colors for each guess
max_attempts = 5
game_over = False
win = False
message = ""

# Function to check guess and return colors
def get_feedback(guess, secret):
    colors = []
    for i in range(5):
        if guess[i] == secret[i]:
            colors.append(GREEN)
        elif guess[i] in secret:
            colors.append(YELLOW)
        else:
            colors.append(RED)
    return colors

# Main loop
while True:
    screen.fill(BG_COLOR)

    # Main card
    pygame.draw.rect(screen, CARD_COLOR, (110, 40, 680, 620), border_radius=28)

    # Title
    title_text = title_font.render("Number Password Game", True, WHITE)
    screen.blit(title_text, (248, 58))

    subtitle = small_font.render("Guess the 5-digit secret code in 5 chances!", True, GRAY)
    screen.blit(subtitle, (265, 100))

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if not game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    current_guess = current_guess[:-1]

                elif event.key == pygame.K_RETURN:
                    if len(current_guess) == 5:
                        guesses.append(current_guess)
                        feedbacks.append(get_feedback(current_guess, secret_password))

                        if current_guess == secret_password:
                            win = True
                            game_over = True
                            message = "You cracked the password!"
                        elif len(guesses) >= max_attempts:
                            game_over = True
                            message = f"Game Over! Password was {secret_password}"

                        current_guess = ""

                else:
                    if event.unicode.isdigit() and len(current_guess) < 5:
                        current_guess += event.unicode

    # Draw previous guesses
    start_x = 250
    start_y = 150
    box_size = 75
    gap = 18

    for row in range(max_attempts):
        y = start_y + row * 90

        for col in range(5):
            x = start_x + col * (box_size + gap)

            # Default box color
            box_color = GRAY
            digit = ""

            # If this row has already been guessed
            if row < len(guesses):
                digit = guesses[row][col]
                box_color = feedbacks[row][col]

            # Current typing row
            elif row == len(guesses):
                if col < len(current_guess):
                    digit = current_guess[col]
                box_color = WHITE

            pygame.draw.rect(screen, box_color, (x, y, box_size, box_size), border_radius=14)

            if digit != "":
                digit_text = box_font.render(digit, True, BLACK)
                text_rect = digit_text.get_rect(center=(x + box_size//2, y + box_size//2))
                screen.blit(digit_text, text_rect)

    # Attempts left
    attempts_left = max_attempts - len(guesses)
    attempts_text = text_font.render(f"Attempts Left: {attempts_left}", True, WHITE)
    attempts_rect=attempts_text.get_rect(center=(WIDTH // 2,640))
    screen.blit(attempts_text, (395,628))

    # End message
    if game_over:
        if win:
            message_text= text_font.render(message,True,WHITE)
            message_rect=message_text.get_rect(center=(WIDTH // 2,560))
            screen.blit(message_text,(349,598))
        else:
            message_text = text_font.render(message, True, WHITE)
            screen.blit(message_text, (310, 598))
            message_rect=message_text.get_rect(center=(WIDTH//2,600))

    pygame.display.update()