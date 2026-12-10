"""
Parity tests: does the web version draw the same screens as the original?

The original program needs tkinter and a window. The test server has
neither. So these tests load original_tkinter.py with a FAKE tkinter: a
small stand-in Text widget that records each character and color in a grid.
Then the original load_page() runs as written, and its grid is compared with
the grid from screen.compose() for all 200 pages.
"""

import importlib.util
import os
import sys
import types
from datetime import datetime

import pytest

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

import pages                        # noqa: E402
import screen                       # noqa: E402

FIXED_NOW = datetime(2026, 12, 10, 19, 47, 5)


# ----------------------------------------------------------------------
# A fake tkinter, just big enough for the original program to run.
# ----------------------------------------------------------------------
def _pos(index):
    row, col = index.split(".")
    return int(row), int(col)


class FakeText:
    def __init__(self, root, **options):
        self.lines = [""]
        self.tags = {}                      # (row, col) -> {"fg": name, "bg": name}

    def pack(self, **kw): pass
    def bind(self, *a): pass
    def configure(self, **kw): pass
    def tag_configure(self, *a, **kw): pass

    def delete(self, start, end):
        if start == "1.0" and end == "end":
            self.lines, self.tags = [""], {}
            return
        (r, c1), (_, c2) = _pos(start), _pos(end)
        line = self.lines[r - 1]
        self.lines[r - 1] = line[:c1] + line[c2:]
        for c in range(c1, c2):
            self.tags.pop((r, c), None)

    def insert(self, index, text):
        if index == "1.0" and "\n" in text:
            self.lines = text.split("\n")
            return
        r, c = _pos(index)
        line = self.lines[r - 1]
        self.lines[r - 1] = line[:c] + text + line[c:]

    def tag_add(self, tag, start, end):
        kind, color = tag.split("_", 1)
        (r, c1), (_, c2) = _pos(start), _pos(end)
        for c in range(c1, c2):
            self.tags.setdefault((r, c), {})[kind] = color

    def grid(self):
        """The same shape screen.compose() returns."""
        out = {}
        for r in range(1, screen.ROWS + 1):
            out[r] = []
            for c in range(screen.COLS):
                cell = self.tags.get((r, c), {})
                out[r].append([self.lines[r - 1][c], cell.get("fg", "white"),
                               cell.get("bg", "black")])
        return out


class FakeRoot:
    def title(self, *a): pass
    def geometry(self, *a): pass
    def resizable(self, *a): pass
    def configure(self, **kw): pass
    def bind(self, *a): pass
    def after(self, *a): pass               # timers are not run


class FixedDatetime:
    @staticmethod
    def now():
        return FIXED_NOW


@pytest.fixture
def original(monkeypatch):
    fake_tk = types.ModuleType("tkinter")
    fake_tk.Text, fake_tk.Tk = FakeText, FakeRoot
    monkeypatch.setitem(sys.modules, "tkinter", fake_tk)
    spec = importlib.util.spec_from_file_location(
        "original_tkinter", os.path.join(HERE, "original_tkinter.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, "datetime", FixedDatetime)
    return module


# ----------------------------------------------------------------------
# Tests
# ----------------------------------------------------------------------
def test_page_data_block_is_word_for_word():
    with open(os.path.join(HERE, "original_tkinter.py"), encoding="utf-8") as f:
        original_src = f.read()
    with open(os.path.join(HERE, "pages.py"), encoding="utf-8") as f:
        port_src = f.read()
    block = port_src[port_src.index("COLORS = {"):].strip()
    assert block in original_src


def test_page_data_is_equal(original):
    assert pages.COLORS == original.COLORS
    assert pages.build_wetj47_pages() == original.build_wetj47_pages()


def test_two_hundred_pages_and_all_links_are_valid():
    data = pages.build_wetj47_pages()
    assert sorted(data) == list(range(100, 300))
    for num, page in data.items():
        assert len(page["fastext"]) == 4
        for target in page["fastext"]:
            assert 100 <= target <= 299, f"page {num} links to {target}"
        for row, col, text, fg, bg in page["lines"]:
            assert 2 <= row <= 22, f"page {num} writes on reserved row {row}"
            assert fg in pages.COLORS and bg in pages.COLORS


@pytest.mark.parametrize("page_num", range(100, 300))
def test_every_screen_matches_the_original(original, page_num):
    app = original.TeleWETJ47(FakeRoot())
    app.load_page(page_num)
    expected = app.screen.grid()
    shown, actual = screen.compose(pages.build_wetj47_pages(), page_num, now=FIXED_NOW)
    assert shown == app.current_page == page_num
    for row in range(1, 25):
        assert actual[row] == expected[row], f"page {page_num}, row {row} differs"


@pytest.mark.parametrize("asked, shown", [(99, 299), (300, 100), (100, 100), (299, 299)])
def test_page_wrap_matches_the_original(original, asked, shown):
    app = original.TeleWETJ47(FakeRoot())
    app.load_page(asked)
    assert app.current_page == shown == screen.wrap_page(asked)


def test_bad_number_shows_err_like_the_original(original):
    app = original.TeleWETJ47(FakeRoot())
    for ch in "350":
        app.on_key(types.SimpleNamespace(char=ch))
    expected = app.screen.grid()[1][:4]
    _, actual = screen.compose(pages.build_wetj47_pages(), 100, now=FIXED_NOW, error=True)
    assert actual[1][:4] == expected == [["E", "red", "black"], ["R", "red", "black"],
                                         ["R", "red", "black"], [" ", "red", "black"]]


def test_good_number_loads_the_page_like_the_original(original):
    app = original.TeleWETJ47(FakeRoot())
    for ch in "204":
        app.on_key(types.SimpleNamespace(char=ch))
    assert app.current_page == 204


def test_long_title_is_cut_at_40_columns():
    """Page 201's title is 42 characters. Both versions show only 40."""
    data = pages.build_wetj47_pages()
    title = data[201]["lines"][0][2]
    assert len(title) > 40
    _, grid = screen.compose(data, 201, now=FIXED_NOW)
    assert "".join(c[0] for c in grid[2]) == title[:40]


@pytest.mark.parametrize("col, slot", [(0, 0), (9, 0), (10, 1), (25, 2), (39, 3)])
def test_fastext_slot_matches_original_formula(col, slot):
    assert screen.fastext_slot(col) == slot
