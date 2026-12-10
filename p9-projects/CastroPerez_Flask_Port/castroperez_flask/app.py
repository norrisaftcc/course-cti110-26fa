"""
TeleWETJ-47 - Flask version
===========================
Port of Jesus Castro Perez's CTI 110 final project from a tkinter window to
a web page. Three layers:

  pages.py       The 200 Teletext pages. Copied word for word from the original.
  screen.py      Draws one page into a 24 x 40 grid (replaces the Text widget).
  app.py         This file. Web routes (replace the tkinter window and events).
  static/tv.js   Keys and clock in the browser (replace bind() and after()).

| Original (tkinter)          | Web version                         |
|-----------------------------|-------------------------------------|
| load_page(n)                | GET /page/<n>                       |
| on_click() on Fastext row   | Links on row 24                     |
| on_key() 3 digits           | tv.js types into row 1, then /page  |
| <Left> / <Right>            | tv.js goes to /page/<n-1> or <n+1>  |
| update_clock() every 1 s    | tv.js updates row 1, column 32      |

Run it:   flask --app app run      then open http://127.0.0.1:5000
"""

from flask import Flask, redirect, render_template, request, url_for

from pages import COLORS, build_wetj47_pages
from screen import FIRST_PAGE, LAST_PAGE, compose, wrap_page


def create_app(test_config=None):
    app = Flask(__name__)
    if test_config:
        app.config.from_mapping(test_config)
    pages = build_wetj47_pages()        # built once, like the original __init__

    def show(page_num, error=False):
        page_num, screen = compose(pages, page_num, error=error)
        return render_template("tv.html", page_num=page_num, screen=screen,
                               fastext=pages[page_num]["fastext"], colors=COLORS,
                               first=FIRST_PAGE, last=LAST_PAGE)

    @app.get("/")
    def home():
        return redirect(url_for("page", page_num=FIRST_PAGE))

    @app.get("/page/<int:page_num>")
    def page(page_num):
        wrapped = wrap_page(page_num)
        if wrapped != page_num:                 # 300 -> 100, 99 -> 299
            return redirect(url_for("page", page_num=wrapped))
        return show(page_num)

    @app.get("/go")
    def go():
        """Page-number form (for phones and for browsers with no JavaScript)."""
        current = wrap_page(request.args.get("from", FIRST_PAGE, type=int))
        target = request.args.get("p", "").strip()
        if target.isdigit() and FIRST_PAGE <= int(target) <= LAST_PAGE:
            return redirect(url_for("page", page_num=int(target)))
        return show(current, error=True), 200   # original shows ERR and stays

    return app


app = create_app()
