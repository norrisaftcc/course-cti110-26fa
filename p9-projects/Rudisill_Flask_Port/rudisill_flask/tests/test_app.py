"""
Route tests: does each web page do what the matching menu choice did?
These use Flask's test client, so no server or browser is needed.
"""

import json
import random

import todo_core as core


def saved(app):
    with open(app.config["TASK_FILE"], encoding="utf-8") as f:
        tasks = json.load(f)
    with open(app.config["GAME_FILE"], encoding="utf-8") as f:
        game = json.load(f)
    return tasks, game


def add(client, title="Read chapter 5", size="small", due="2026-12-09", boss=""):
    return client.post("/tasks/add", data={"title": title, "size": size, "due": due,
                                           "boss_confirm": boss},
                       follow_redirects=True)


def test_home_page_shows_starting_stats(client):
    page = client.get("/").get_data(as_text=True)
    assert "Level 1: 🧵 Chain Starter" in page
    assert "Vault: 0" in page
    assert "No tasks yet" in page


def test_add_task_saves_to_the_same_json_files(client, app):
    page = add(client).get_data(as_text=True)
    assert "Added: 🟢 Read chapter 5" in page            # message from the original
    tasks, game = saved(app)
    assert tasks[0]["title"] == "Read chapter 5"
    assert tasks[0]["size"] == "small"
    assert game["next_id"] == 2


def test_quick_add(client, app):
    client.post("/tasks/add", data={"quick": "Email Sam, 2, 12/10/2026"})
    tasks, _ = saved(app)
    assert tasks[0]["size"] == "medium"
    assert tasks[0]["due"] == "2026-12-10"


def test_bad_date_is_refused(client, app):
    page = add(client, due="soon").get_data(as_text=True)
    assert "couldn&#39;t read that date" in page
    assert saved(app)[0] == []


def test_boss_needs_the_confirm_box(client, app):
    add(client, title="Whole course", size="boss")
    assert saved(app)[0] == []
    add(client, title="Whole course", size="boss", boss="y")
    assert saved(app)[0][0]["size"] == "boss"


def test_check_off_early_scores_like_the_cli(client, app, monkeypatch):
    monkeypatch.setattr(random, "randint", lambda a, b: 2)     # no critical hit
    add(client, due="2026-12-09")                               # 2 days early
    page = client.post("/tasks/1/check", follow_redirects=True).get_data(as_text=True)
    assert "early bonus +10%" in page
    tasks, game = saved(app)
    assert tasks[0]["done"] is True
    assert tasks[0]["points_earned"] == 11                      # 10 * 1.10
    assert game["vault"] == game["lifetime"] == 11


def test_uncheck_takes_back_exactly_the_points(client, app):
    add(client)
    client.post("/tasks/1/check")
    earned = saved(app)[0][0]["points_earned"]
    page = client.post("/tasks/1/uncheck", follow_redirects=True).get_data(as_text=True)
    assert f"(-{earned} points)" in page
    tasks, game = saved(app)
    assert tasks[0]["done"] is False and game["vault"] == 0


def test_cannot_check_off_twice(client, app):
    add(client)
    client.post("/tasks/1/check")
    vault = saved(app)[1]["vault"]
    page = client.post("/tasks/1/check", follow_redirects=True).get_data(as_text=True)
    assert "not available" in page
    assert saved(app)[1]["vault"] == vault


def test_remove_task(client, app):
    add(client)
    client.post("/tasks/1/remove")
    assert saved(app)[0] == []


def test_boss_gives_a_chest_and_chest_gives_a_reward(client, app):
    add(client, title="Course", size="boss", due="2026-12-20", boss="y")
    client.post("/tasks/1/check")
    assert saved(app)[1]["chests"] == ["boss"]
    page = client.post("/chests/open", data={"number": 1},
                       follow_redirects=True).get_data(as_text=True)
    assert "You got:" in page
    game = saved(app)[1]
    assert game["chests"] == []
    assert game["inventory"][0]["tier"] != "bronze"            # boss chests skip Bronze


def test_shop_refuses_when_poor_and_sells_when_rich(client, app):
    page = client.post("/shop/buy", data={"number": 1},
                       follow_redirects=True).get_data(as_text=True)
    assert "Not enough points yet" in page
    # Give the player points the same way a save file would hold them.
    _, game = saved(app)
    game["vault"] = 100
    core.save_json(app.config["GAME_FILE"], game)
    client.post("/shop/buy", data={"number": 1})
    game = saved(app)[1]
    assert game["vault"] == 70
    assert game["inventory"][0]["name"] == "30 minutes of scrolling"


def test_locked_tier_cannot_be_bought(client, app):
    client.get("/")
    _, game = saved(app)
    game["vault"] = 1000
    core.save_json(app.config["GAME_FILE"], game)
    page = client.post("/shop/buy", data={"number": 4},       # Silver, needs Level 2
                       follow_redirects=True).get_data(as_text=True)
    assert "unlocks at Level 2" in page
    assert saved(app)[1]["vault"] == 1000


def test_yarn_reward_respects_weekly_cap(client, app):
    client.get("/")
    _, game = saved(app)
    game["inventory"] = [{"name": "Yarn shopping (max $20)", "tier": "gold",
                          "source": "chest", "earned": "2026-12-07"}]
    core.save_json(app.config["GAME_FILE"], game)
    page = client.post("/inventory/use", data={"number": 1, "spent": "25"},
                       follow_redirects=True).get_data(as_text=True)
    assert "over your remaining $20.00" in page
    client.post("/inventory/use", data={"number": 1, "spent": "$12.50"})
    game = saved(app)[1]
    assert game["inventory"] == []
    assert game["yarn_spent"] == 12.5


def test_week_rollover_message_shows_on_the_page(client, app, clock):
    for day in range(4):                                       # 4 active days
        add(client, title=f"Day {day}", due="2026-12-12")
        client.post(f"/tasks/{day + 1}/check")
        clock.advance(days=1)
    clock.advance(days=3)                                      # into next week
    page = client.get("/").get_data(as_text=True)
    assert "Streak extended to 1 week!" in page
    assert saved(app)[1]["streak_weeks"] == 1


def test_badges_page(client):
    page = client.get("/badges").get_data(as_text=True)
    assert "Defeat your first Boss task" in page
    assert page.count("???") == len(core.BADGES)


def test_cli_can_read_what_the_web_saved(client, app):
    """Same save files: a player can switch between terminal and browser."""
    add(client)
    client.post("/tasks/1/check")
    core.TASK_FILE, core.GAME_FILE = app.config["TASK_FILE"], app.config["GAME_FILE"]
    game = core.load_game()
    tasks = core.load_tasks(game)
    assert tasks[0]["done"] is True
    assert game["vault"] == tasks[0]["points_earned"]
