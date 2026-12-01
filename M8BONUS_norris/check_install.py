# check_install.py
# Run this file first. It tells you if Pygame works on this computer.
#
# Do NOT name your own file pygame.py. Python would import your file
# instead of the library, and nothing would work.

import sys
import pygame

print("Python:", sys.version.split()[0])
print("Pygame:", pygame.version.ver)

pygame.init()
screen = pygame.display.set_mode((300, 120))
pygame.display.set_caption("Pygame works!")
screen.fill((30, 160, 90))
pygame.display.update()
pygame.time.wait(2000)  # 2000 milliseconds = 2 seconds
pygame.quit()

print("A green window opened for 2 seconds. You are ready.")
