import pygame
import sys

# Initialize pygame
pygame.init()

# Set up the display
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Line Across Screen")

# Define colors
white = (255, 255, 255)
black = (0, 0, 0)

# Main loop
running = True
while running:
    screen.fill(white)

    # Draw a line from left to right across the screen
    pygame.draw.line(screen, black, (0, height // 2), (width, height // 2), 5)

    pygame.display.flip()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()
sys.exit()