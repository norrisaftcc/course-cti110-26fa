# TeleWETJ-47 – Flask port

Original program: Jesus Castro Perez, CTI 110 final project (`TeleWETJ Project.py`).
This folder moves that program from a tkinter window to a web page. The 200 pages, the colors, and the screen layout do not change.

## Run it

```
pip install flask pytest
flask --app app run
```

Open http://127.0.0.1:5000 in a browser. Type three digits to go to a page. Use ← and → for the previous and next page. Click a colored Fastext button on the bottom row.

Run the tests:

```
python -m pytest -q
```

## How the port is built

| File | Job | Changed from the original? |
|---|---|---|
| `original_tkinter.py` | The original program. The tests run it. | **No.** Renamed only (no space in the name). |
| `pages.py` | `COLORS` and `build_wetj47_pages()`. | **No.** Copied word for word. A test checks this. |
| `screen.py` | Draws one page into a 24 × 40 grid. | **Rewritten.** Same steps as `load_page()` and `write_row()`. |
| `app.py` | Web routes. | **New.** Replaces the `TeleWETJ47` window class. |
| `templates/tv.html`, `static/` | The screen in HTML, CSS, and JavaScript. | **New.** Replaces the `Text` widget and `bind()` / `after()`. |

### Step 1: Find the data and the display

The original has two parts:

1. **Data.** `build_wetj47_pages()` makes a dictionary of pages. It does not use tkinter.
2. **Display.** The `TeleWETJ47` class draws pages in a tkinter `Text` widget and reads keys and mouse clicks.

A web server has no window. So part 1 moves as it is, and part 2 must be rewritten.

### Step 2: Move the data with no change

`pages.py` holds the data block, copied word for word. The test `test_page_data_block_is_word_for_word` fails if a person edits it.

### Step 3: Draw into a grid, not a widget

The original `write_row()` writes text and color tags into the `Text` widget. `screen.write_row()` writes the same text and colors into a Python grid: 24 rows, 40 columns, one `[character, fg, bg]` per cell. `screen.compose()` calls it in the same order as the original `load_page()`. The template turns the grid into colored HTML.

### Step 4: Map each event to the web

| Original (tkinter) | Web version |
|---|---|
| `load_page(n)` | `GET /page/<n>` |
| Page below 100 → 299, above 299 → 100 | The route redirects (for example `/page/300` → `/page/100`) |
| `on_click()` on row 24 | Four links on row 24 |
| `on_key()`: 3 digits, `P12-`, `ERR` | `tv.js` does the same on row 1 |
| `<Left>` / `<Right>` | `tv.js` |
| `update_clock()` every second | `tv.js` |
| (no equivalent) | A "Page" box for phones and for browsers without JavaScript |

### Step 5: Prove that the screens did not change

`tests/test_parity.py` loads the **original** program with a fake `tkinter` module. The fake `Text` widget records each character and color in a grid. The original `load_page()` runs as written. The test then compares its grid with the grid from `screen.compose()`, cell by cell, for all 200 pages.

Other parity tests check the page wrap, the `ERR` display for a bad page number, the 40-column cut-off, and the Fastext click formula.

`tests/test_app.py` uses the Flask test client to check each route.

## Things to know

* **Long titles.** The title of page 201 has 42 characters. The screen has 40 columns. Pages 203 and 204 have 41. Both versions cut them at 40, so page 204 shows "20" in place of "204".
* **Clock.** The server writes the date. The browser writes the time. They use the clocks of different computers.
* **Fake tkinter.** The fake `Text` widget models only what this program uses. It does not model tag priority or tag inheritance on insert. This program does not depend on either.
* **Fonts.** The original asks for Courier New. The web page asks for Courier New and then uses a different fixed-width font if Courier New is not installed.
