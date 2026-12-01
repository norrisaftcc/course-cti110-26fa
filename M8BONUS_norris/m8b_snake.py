# m8bonus_4_coin_catcher.py -> Snake Edition
# Converted from Coin Catcher with minimal changes.

import sys
import random
import pygame

pygame.init()

FPS = 12                             # CHANGED: Slower tick rate for grid movement
FPSCLOCK = pygame.time.Clock()

WINDOWWIDTH = 500
WINDOWHEIGHT = 400
CELL_SIZE = 20                       # NEW: Grid size matching the 20x20 coin size
DISPLAYSURF = pygame.display.set_mode((WINDOWWIDTH, WINDOWHEIGHT))
pygame.display.set_caption('Snake - Norris')
FONT = pygame.font.Font(None, 36)

BG     = ( 25,  30,  50)
GREEN  = ( 80, 200, 120)
GOLD   = (255, 215,   0)
WHITE  = (255, 255, 255)

GAME_SECONDS = 60                    # CHANGED: More time for Snake (or remove timer)
NUM_COINS = 1                        # CHANGED: One apple/coin on screen at a time
COIN_VALUE = 1


def random_coin():
    """Return a new coin Rect snapped to the 20px grid."""
    x = random.randrange(0, WINDOWWIDTH, CELL_SIZE)
    y = random.randrange(40, WINDOWHEIGHT, CELL_SIZE)
    return pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)


def reset_game():
    """Reset snake segments, direction, food, and score."""
    snake = [
        pygame.Rect(240, 200, CELL_SIZE, CELL_SIZE),
        pygame.Rect(220, 200, CELL_SIZE, CELL_SIZE),
        pygame.Rect(200, 200, CELL_SIZE, CELL_SIZE),
    ]
    return snake, (CELL_SIZE, 0), [random_coin() for _ in range(NUM_COINS)], 0, pygame.time.get_ticks(), False


snake, direction, coins, score, start_ticks, game_over = reset_game()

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
            if event.key == pygame.K_r and game_over:
                snake, direction, coins, score, start_ticks, game_over = reset_game()
            # CHANGED: Arrow keys set velocity vector instead of moving directly (preventing 180-turns)
            elif event.key == pygame.K_LEFT and direction[0] == 0:
                direction = (-CELL_SIZE, 0)
            elif event.key == pygame.K_RIGHT and direction[0] == 0:
                direction = (CELL_SIZE, 0)
            elif event.key == pygame.K_UP and direction[1] == 0:
                direction = (0, -CELL_SIZE)
            elif event.key == pygame.K_DOWN and direction[1] == 0:
                direction = (0, CELL_SIZE)

    # 2. UPDATE
    elapsed = (pygame.time.get_ticks() - start_ticks) // 1000
    seconds_left = max(0, GAME_SECONDS - elapsed)
    if seconds_left == 0:
        game_over = True

    if not game_over:
        # Move snake by inserting a new head Rect and dropping the tail unless eating
        new_head = snake[0].move(direction)

        # Wall or self-collision triggers Game Over
        if not DISPLAYSURF.get_rect().contains(new_head) or new_head in snake:
            game_over = True
        else:
            snake.insert(0, new_head)
            ate_coin = False
            for coin in coins[:]:
                if new_head.colliderect(coin):
                    coins.remove(coin)
                    coins.append(random_coin())
                    score += COIN_VALUE
                    ate_coin = True
            if not ate_coin:
                snake.pop()

    # 3. DRAW
    DISPLAYSURF.fill(BG)
    for coin in coins:
        pygame.draw.ellipse(DISPLAYSURF, GOLD, coin)
    for segment in snake:
        pygame.draw.rect(DISPLAYSURF, GREEN, segment)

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