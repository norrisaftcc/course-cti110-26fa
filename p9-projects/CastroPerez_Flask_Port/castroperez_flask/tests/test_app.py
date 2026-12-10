"""Route tests with the Flask test client (no server or browser needed)."""

import html as html_lib
import os
import re
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app          # noqa: E402


@pytest.fixture
def client():
    return create_app({"TESTING": True}).test_client()


def screen_text(html):
    """The visible characters of the screen, one string per row."""
    rows = re.findall(r'<div class="row" data-row="\d+">(.*?)</div>', html, re.S)
    return [html_lib.unescape("".join(re.findall(r"<span[^>]*>(.*?)</span>", row, re.S)))
            for row in rows]


def test_home_goes_to_page_100(client):
    response = client.get("/")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/page/100")


def test_page_100_shows_the_main_directory(client):
    html = client.get("/page/100").get_data(as_text=True)
    rows = screen_text(html)
    assert len(rows) == 24
    assert all(len(r) == 40 for r in rows)
    assert rows[0].startswith("P100  WETJ-47 100")
    assert "MAIN DIRECTORY (PAGES 100 - 299)" in rows[4]
    assert rows[23] == " Red:101   Grn:150   Yel:200   Cyn:250  "


def test_fastext_buttons_link_to_their_pages(client):
    html = client.get("/page/200").get_data(as_text=True)
    links = re.findall(r'class="fastext" href="/page/(\d+)"', html)
    assert links == ["201", "202", "203", "204"]


@pytest.mark.parametrize("asked, shown", [(99, 299), (300, 100), (1000, 100), (0, 299)])
def test_out_of_range_pages_wrap(client, asked, shown):
    response = client.get(f"/page/{asked}")
    assert response.headers["Location"].endswith(f"/page/{shown}")


def test_generated_page_shows_its_section(client):
    rows = screen_text(client.get("/page/233").get_data(as_text=True))
    assert "WETJ SPORTS" in rows[1]
    assert "PAGE 233 OF 299" in rows[4]


def test_go_form_jumps_to_a_good_page(client):
    response = client.get("/go?p=280&from=100")
    assert response.headers["Location"].endswith("/page/280")


@pytest.mark.parametrize("bad", ["350", "42", "abc", ""])
def test_go_form_shows_err_for_a_bad_page(client, bad):
    response = client.get(f"/go?p={bad}&from=150")
    assert response.status_code == 200
    rows = screen_text(response.get_data(as_text=True))
    assert rows[0].startswith("ERR ")
    assert "TONIGHT ON WETJ" in rows[4]     # still on page 150


def test_page_colors_come_from_the_original_table(client):
    html = client.get("/page/101").get_data(as_text=True)
    assert ".b-red { background: #FF0000; }" in html
    assert 'class="f-white b-red"> </span>' in html
