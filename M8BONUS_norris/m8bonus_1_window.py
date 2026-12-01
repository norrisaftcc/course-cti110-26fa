# m8bonus_1_window.py
# PART 1: A window and a game loop.
#
# Tags in the comments:
#   KEEP = do not change this line.
#   EDIT = change this line to make it yours.
#   TRY  = predict what happens, then test it.
#   AI   = a good place to ask an AI tool (use PLAN, GATE, EXECUTE).
#
# The structure of this file follows the Pygame Basics chapter of
# "Making Games with Python & Pygame" by Al Sweigart (CC BY-NC-SA 3.0).

import sys
import pygame

pygame.init()                                   # KEEP: start Pygame

WINDOWWIDTH = 800                               # EDIT: width in pixels
WINDOWHEIGHT = 600                              # EDIT: height in pixels
DISPLAYSURF = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))  # KEEP
pygame.display.set_caption('Hello, Norris!')  # EDIT: use your last name

#SKYBLUE = (135, 206, 235)                       # EDIT: (red, green, blue), 0 to 255
SKYBLUE = (97, 64, 81)                           # actually eggplant

while True:                                     # KEEP: this is the game loop
    # 1. EVENTS: ask Pygame what the player did.
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:           # the player clicked the X
            pygame.quit()
            sys.exit()
    

    # 2. UPDATE: change the game state. Nothing to change yet.

    # 3. DRAW: paint this frame.
    DISPLAYSURF.fill(SKYBLUE)

    # 4. SHOW: put the finished frame on the screen.
    pygame.display.update()


# TRY 1: Change SKYBLUE to (255, 0, 0). Which color do you get?
# TRY 2: Delete the whole "for event" block. Run it. Click the X.
#        What happens? Predict first.
# TRY 3: Delete pygame.display.update(). What color is the window?
# TRY 4: Change set_mode((WINDOWWIDTH, WINDOWHEIGHT)) to
#        set_mode(WINDOWWIDTH, WINDOWHEIGHT). Read the error message.
