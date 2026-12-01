# m8bonus_3_move.py
# PART 3: Keys, motion, and frames per second.
#
# KEEP = do not change.  EDIT = change it.  TRY = predict, then test.
# AI = good place to ask an AI tool (PLAN, GATE, EXECUTE).

import sys
import pygame

pygame.init()

FPS = 60                                  # EDIT: frames per second
FPSCLOCK = pygame.time.Clock()            # KEEP: the clock that sets the speed

WINDOWWIDTH = 400
WINDOWHEIGHT = 300
DISPLAYSURF = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))
pygame.display.set_caption('Move - Norris')     # EDIT: your last name

BG     = ( 20,  24,  40)
GREEN  = ( 80, 200, 120)
RED    = (240,  90,  90)

# The player: a Rect. The keys change player.x and player.y.
player = pygame.Rect(190, 140, 30, 30)
PLAYER_SPEED = 5                          # EDIT: pixels per frame
boosted = False                           # state: is the boost on?

# The ball: it moves by itself. dx and dy are pixels per frame.
ball = pygame.Rect(50, 50, 25, 25)
ball_dx = 3                               # EDIT: + moves right, - moves left
ball_dy = 2                               # EDIT: + moves DOWN, - moves up

while True:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:         # one event per key PRESS
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key == pygame.K_SPACE:
                boosted = not boosted              # flip True <-> False

    # 2. UPDATE
    speed = PLAYER_SPEED * 2 if boosted else PLAYER_SPEED
    keys = pygame.key.get_pressed()                # keys that are HELD now
    if keys[pygame.K_LEFT]:
        player.x -= speed
    if keys[pygame.K_RIGHT]:
        player.x += speed
    if keys[pygame.K_UP]:
        player.y -= speed
    if keys[pygame.K_DOWN]:
        player.y += speed
    #player.clamp_ip(DISPLAYSURF.get_rect())        # keep the player inside the window

    ball.x += ball_dx
    ball.y += ball_dy
    if ball.left < 0 or ball.right > WINDOWWIDTH:  # hit a side wall
        ball_dx = -ball_dx
    if ball.top < 0 or ball.bottom > WINDOWHEIGHT: # hit the top or bottom
        ball_dy = -ball_dy

    # 3. DRAW
    DISPLAYSURF.fill(BG)
    pygame.draw.rect(DISPLAYSURF, GREEN, player)
    pygame.draw.ellipse(DISPLAYSURF, RED, ball)

    # 4. SHOW, then wait so the loop runs at FPS frames per second.
    pygame.display.update()
    FPSCLOCK.tick(FPS)


# TRY 1: Set FPS to 5. Predict what you see. Then set it to 60.
# TRY 2: Delete FPSCLOCK.tick(FPS). Predict the ball speed. Then test.
# TRY 3: Delete DISPLAYSURF.fill(BG). What do you see? Why?
# TRY 4: Delete the player.clamp_ip line. Drive the player off the screen.
# TRY 5: Hold LEFT and UP together. Each frame the player moves 5 pixels
#        left AND 5 pixels up. How many pixels is that along the diagonal?
#        Use a^2 + b^2 = c^2. Is the diagonal faster than straight?
# TRY 6: Change KEYDOWN to KEYUP. When does the boost flip now?
# AI:    Ask an AI tool to plan WASD keys that work with the arrow keys.
#        Read the plan before it writes code.
