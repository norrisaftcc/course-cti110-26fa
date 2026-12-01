# m8bonus_2_shapes.py
# PART 2: Colors, Rects, and shapes. You drew a house with turtle.
# Now draw the same house with Pygame.
#
# KEEP = do not change.  EDIT = change it.  TRY = predict, then test.
# AI = good place to ask an AI tool (PLAN, GATE, EXECUTE).

import sys
import pygame

pygame.init()

WINDOWWIDTH = 400
WINDOWHEIGHT = 300
DISPLAYSURF = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))
pygame.display.set_caption('Shapes - Norris')   # EDIT: your last name

# Colors are (red, green, blue). Each number is 0 to 255.
#            R    G    B
SKY      = (135, 206, 235)
GRASS    = ( 70, 160,  70)
WALL     = (230, 200, 140)    # EDIT: pick a new wall color
ROOF     = (170,  50,  50)
DOOR     = ( 90,  60,  30)
SUN      = (255, 220,   0)
WHITE    = (255, 255, 255)
BLACK    = (  0,   0,   0)
TRUNK    = (101,  67,  33)    # AI: tree trunk color
LEAVES   = ( 34, 120,  34)    # AI: tree canopy color

# A Rect is (left, top, width, height).
# x grows to the RIGHT. y grows DOWN. The top-left corner is (0, 0).
house = pygame.Rect(140, 150, 120, 100)           # EDIT: move or resize it
#house = pygame.Rect(140, 100, 120, 100)
# Place a Rect by one of its named points instead of doing math.
door = pygame.Rect(0, 0, 30, 50)
door.midbottom = house.midbottom                  # KEEP: door sits on the bottom edge

# A polygon is a list of points. The roof uses three points.
roof_peak = (house.centerx, house.top - 60)
roof = [house.topleft, house.topright, roof_peak]

# Adding a window 
window1 = pygame.Rect(205, 160, 25, 25)
window2 = pygame.Rect(165, 160, 25, 25)

# AI: Tree setup (one Rect trunk + one circle canopy)
trunk = pygame.Rect(50, 0, 20, 100)
trunk.bottom = 250
canopy_center = (trunk.centerx, trunk.top)
canopy_radius = 35

# The console shows the Rect values. Compare them to the picture.
print('house.topleft    =', house.topleft)
print('house.bottomright=', house.bottomright)
print('house.center     =', house.center)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # DRAW ORDER MATTERS. Later shapes cover earlier shapes.
    
    DISPLAYSURF.fill(SKY)
    pygame.draw.rect(DISPLAYSURF, GRASS, (0, 250, WINDOWWIDTH, 50))
    
    pygame.draw.ellipse(DISPLAYSURF, WHITE, (40, 40, 90, 40))   # a cloud
    pygame.draw.circle(DISPLAYSURF, SUN, (340, 50), 30)
    
    # AI: Draw tree trunk first, then canopy on top
    pygame.draw.rect(DISPLAYSURF, TRUNK, trunk)
    pygame.draw.circle(DISPLAYSURF, LEAVES, canopy_center, canopy_radius)
    
    pygame.draw.rect(DISPLAYSURF, WALL, house)
    pygame.draw.polygon(DISPLAYSURF, ROOF, roof)
    pygame.draw.rect(DISPLAYSURF, DOOR, door)
    pygame.draw.line(DISPLAYSURF, BLACK, (0, 250), (WINDOWWIDTH, 250), 2)
    pygame.draw.rect(DISPLAYSURF, SKY, window1)
    pygame.draw.rect(DISPLAYSURF, SKY, window2)

    pygame.display.update()


# TRY 1: Change house to pygame.Rect(140, 100, 120, 100). Predict where the
#        roof, the door, and the grass go. Which ones follow the house?
# TRY 2: Move the pygame.draw.circle line to just ABOVE DISPLAYSURF.fill(SKY).
#        Where is the sun? Why?
# TRY 3: Add a window to the house: a 25 by 25 Rect, placed with
#        window.center = house.center. Draw it after the house.
# TRY 4: Change the roof to a flat roof. Use a Rect, not a polygon.
# AI:    Ask an AI tool to plan a tree made of one Rect and one circle.
#        Read the plan before it writes code.
