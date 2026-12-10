"""Shared test setup: a frozen clock, temp save files, and a Flask test client."""

import os
import sys
from datetime import datetime, timedelta

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import todo_core as core          # noqa: E402
import web_actions as actions     # noqa: E402
from app import create_app        # noqa: E402


class FakeTime:
    """Stands in for the `time` module so 'today' is the same in every run."""

    def __init__(self, now):
        self.now = now

    def strftime(self, fmt, *_):
        return self.now.strftime(fmt)

    def localtime(self, *_):
        return self.now.timetuple()

    def sleep(self, *_):
        pass

    def advance(self, days=0, hours=0):
        self.now += timedelta(days=days, hours=hours)


@pytest.fixture
def clock(monkeypatch):
    fake = FakeTime(datetime(2026, 12, 7, 10, 30))     # a Monday morning
    monkeypatch.setattr(core, "time", fake)
    monkeypatch.setattr(actions, "time", fake)
    monkeypatch.setattr(core, "PAUSE", 0)
    return fake


@pytest.fixture
def app(tmp_path, clock):
    app = create_app({
        "TESTING": True,
        "TASK_FILE": str(tmp_path / "tasks.json"),
        "GAME_FILE": str(tmp_path / "game.json"),
    })
    yield app


@pytest.fixture
def client(app):
    return app.test_client()
