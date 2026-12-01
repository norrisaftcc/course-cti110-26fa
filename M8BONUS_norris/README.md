# M8BONUS: Pygame Starter Files

A bonus lab. It is optional. Use it while you work on your final project.

## Where to run these files

Run these files on a computer with a screen. Use IDLE or VS Code on the lab computer, or Python on your own computer.

**Do not use GitHub Codespaces.** Codespaces has no display. A Pygame window cannot open there.

## Install Pygame (once)

Open a terminal. On Windows, you can also use Command Prompt.

    py -m pip install pygame

If that fails, try this command. Pygame CE is a community version. You still write `import pygame`.

    py -m pip install pygame-ce

On Mac or Linux, use `python3 -m pip install pygame`.

Install only one of the two. Do not install both.

Then run `check_install.py`. A green window opens for two seconds. If it does, you are ready.

## Files

| File | Part | What you learn |
|---|---|---|
| `check_install.py` | Setup | Pygame works on this computer |
| `m8bonus_1_window.py` | 1 | A window and the game loop |
| `m8bonus_2_shapes.py` | 2 | Colors, `Rect`, and drawing shapes |
| `m8bonus_3_move.py` | 3 | Keys, motion, frames per second |
| `m8bonus_4_coin_catcher.py` | 4 | A complete game: collision, score, timer |
| `reflection.md` | After | Five short questions |

Open one file. Read the comments. Run it. Do the `TRY` lines. Then go to the next file.

## Comment tags

- `KEEP`: do not change this line.
- `EDIT`: change this line to make it yours.
- `TRY`: predict what happens. Then test it.
- `AI`: a good place to ask an AI tool. Use PLAN, then GATE, then EXECUTE (see the lab page).

## Rules for your files

- Never name a file `pygame.py`. Python would import your file in place of the library.
- Always keep the `QUIT` check. Without it, the window cannot close, and IDLE can freeze.
- Put your last name in the window title. The screenshot needs it.

## The game loop (every file uses it)

    while True:
        1. EVENTS  - ask what the player did
        2. UPDATE  - change the game state
        3. DRAW    - paint this frame
        4. SHOW    - display.update(), then clock.tick(FPS)

## Credit and license

The teaching order and the code style follow the Pygame Basics chapter and the games in
*Making Games with Python & Pygame* by Al Sweigart (https://inventwithpython.com/pygame).
That book is licensed CC BY-NC-SA 3.0. The code in these files is new. These files are
shared under the same license: CC BY-NC-SA 3.0. Use them for teaching. Do not sell them.
