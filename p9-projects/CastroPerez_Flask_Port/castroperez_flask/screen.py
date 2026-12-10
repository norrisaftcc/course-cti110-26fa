"""
TeleWETJ screen builder
=======================
The original draws each page into a tkinter Text widget with write_row().
A web server has no window, so this file draws the same page into a plain
Python grid instead: 24 rows x 40 columns, one (character, fg, bg) per cell.
The HTML template then turns the grid into colored text.

Each function below names the original method it replaces. The steps and
row/column numbers are the same as in the original.
"""

from datetime import datetime

ROWS = 24
COLS = 40
FIRST_PAGE = 100
LAST_PAGE = 299


def wrap_page(page_num):
    """Same wrap rule as the original load_page(): below 100 -> 299, above 299 -> 100."""
    if page_num < FIRST_PAGE:
        return LAST_PAGE
    if page_num > LAST_PAGE:
        return FIRST_PAGE
    return page_num


def blank_screen():
    """Original: insert 24 lines of 40 spaces. Rows are numbered 1-24 like tkinter."""
    return {row: [[" ", "white", "black"] for _ in range(COLS)]
            for row in range(1, ROWS + 1)}


def write_row(screen, row, col, text, fg="white", bg="black"):
    """Original: TeleWETJ47.write_row(). Text past column 40 is cut off."""
    text = text[: COLS - col]
    for i, ch in enumerate(text):
        screen[row][col + i] = [ch, fg, bg]


def compose(pages, page_num, now=None, error=False):
    """
    Original: TeleWETJ47.load_page() followed by update_clock(once=True).
    Returns (page_num, screen). If error is True, row 1 shows ERR the way
    the original on_key() does for a page number out of range.
    """
    now = now or datetime.now()
    page_num = wrap_page(page_num)
    page = pages[page_num]
    screen = blank_screen()

    date_str = now.strftime("%a %d %b")
    write_row(screen, 1, 0, f"P{page_num}  WETJ-47 {page_num}  {date_str}", fg="white")
    for row, col, content, fg, bg in page["lines"]:
        write_row(screen, row, col, content, fg=fg, bg=bg)
    write_row(screen, 23, 0, f" WETJ-47 P{page_num}/299 | youtube.com/@wetj47 ",
              fg="black", bg="white")
    r, g, y, c = page["fastext"]
    write_row(screen, 24, 0,  f" Red:{r}  ", fg="black", bg="red")
    write_row(screen, 24, 10, f" Grn:{g}  ", fg="black", bg="green")
    write_row(screen, 24, 20, f" Yel:{y}  ", fg="black", bg="yellow")
    write_row(screen, 24, 30, f" Cyn:{c}  ", fg="black", bg="cyan")

    # Original update_clock(once=True): time at row 1, column 32.
    write_row(screen, 1, 32, now.strftime("%H:%M:%S"), fg="yellow")
    if error:
        write_row(screen, 1, 0, "ERR ", fg="red")
    return page_num, screen


def fastext_slot(col):
    """Original on_click(): which of the 4 Fastext buttons a column belongs to."""
    return min(col // 10, 3)
