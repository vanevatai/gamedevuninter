import sys

import pygame

print("Program started")

pygame.init()

window = pygame.display.set_mode(size=(600, 480))

print("Program ended")

print("Loop started")

while True:
    # Check for all events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit() # Close window
            sys.exit() # End pygame