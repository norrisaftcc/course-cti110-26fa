# m8bonus_4_coin_catcher.py
# PART 4: A complete game. Catch coins before time runs out.
#
# KEEP = do not change.  EDIT = change it.  TRY = predict, then test.
# AI = good place to ask an AI tool (PLAN, GATE, EXECUTE).
#
# PLAN (write this BEFORE you change the code):
#   Change 1: ...
#   Expected result: ...
#   Change 2: ...
#   Expected result: ...
#   Change 3 (must add new code): ...
#   Expected result: ...

import sys
import random
import pygame

pygame.init()

FPS = 30
FPSCLOCK = pygame.time.Clock()

WINDOWWIDTH = 500
WINDOWHEIGHT = 400
DISPLAYSURF = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))
pygame.display.set_caption('Coin Catcher - Lastname')   # EDIT: your last name
FONT = pygame.font.Font(None, 36)    # None = the built-in font. 36 = size.

BG     = ( 25,  30,  50)
GREEN  = ( 80, 200, 120)
GOLD   = (255, 215,   0)
WHITE  = (255, 255, 255)

GAME_SECONDS = 30                    # EDIT: length of one game
NUM_COINS = 5                        # EDIT: coins on the screen
COIN_VALUE = 1                       # EDIT: points for one coin
PLAYER_SPEED = 6                     # EDIT: pixels per frame


def random_coin():
    """Return a new coin Rect at a random place in the window."""
    x = random.randint(0, WINDOWWIDTH - 20)
    y = random.randint(40, WINDOWHEIGHT - 20)   # start at 40: keep the score text clear
    return pygame.Rect(x, y, 20, 20)


player = pygame.Rect(240, 200, 30, 30)
coins = [random_coin() for i in range(NUM_COINS)]
score = 0
start_ticks = pygame.time.get_ticks()   # milliseconds since Pygame started
game_over = False

while True:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            if event.key == pygame.K_r and game_over:   # play again
                score = 0
                coins = [random_coin() for i in range(NUM_COINS)]
                start_ticks = pygame.time.get_ticks()
                game_over = False

    # 2. UPDATE
    elapsed = (pygame.time.get_ticks() - start_ticks) // 1000   # whole seconds
    seconds_left = max(0, GAME_SECONDS - elapsed)
    if seconds_left == 0:
        game_over = True

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED
        player.clamp_ip(DISPLAYSURF.get_rect())

        for coin in coins[:]:                  # KEEP the [:]. It loops over a COPY.
            if player.colliderect(coin):       # True when the two Rects overlap
                coins.remove(coin)
                coins.append(random_coin())
                score += COIN_VALUE

    # 3. DRAW
    DISPLAYSURF.fill(BG)
    for coin in coins:
        pygame.draw.ellipse(DISPLAYSURF, GOLD, coin)
    pygame.draw.rect(DISPLAYSURF, GREEN, player)

    # Text is a Surface. Render it, then blit (copy) it to the window.
    score_text = FONT.render(f'Score: {score}', True, WHITE)
    DISPLAYSURF.blit(score_text, (10, 8))
    time_text = FONT.render(f'Time: {seconds_left}', True, WHITE)
    DISPLAYSURF.blit(time_text, time_text.get_rect(topright=(WINDOWWIDTH - 10, 8)))

    if game_over:
        over_text = FONT.render('GAME OVER - press R', True, WHITE)
        DISPLAYSURF.blit(over_text, over_text.get_rect(center=DISPLAYSURF.get_rect().center))

    # 4. SHOW
    pygame.display.update()
    FPSCLOCK.tick(FPS)


# CHANGE MENU (pick three for the lab; Change 3 must add new code):
#   - Change GAME_SECONDS, NUM_COINS, COIN_VALUE, or the colors.
#   - Add a bomb: a red Rect. Touching it costs 3 points.
#   - Add the bouncing ball from Part 3 as an enemy. Touching it costs 5 points.
#   - Add a rare blue coin worth 5 points.
#   - Save the high score to a file with json (like DBONUS).
#
# TRY 1: Change player.colliderect(coin) to player.collidepoint(coin.center).
#        Predict: is the game easier or harder? Why?
# TRY 2: Delete the line "coins.append(random_coin())". Predict what the
#        screen looks like after you catch five coins.
# TRY 3: The lines that reset the game appear twice (start and press R).
#        Ask an AI tool to PLAN a function that removes the repeat.
#        Read the plan before it writes code.
