"""
Parity tests: does the web version follow the same rules as the original?

Each test builds two identical copies of a save game:
  * "cli" - changed by the ORIGINAL menu function in todo_core.py, with
            input() answered by a script, exactly as a player would type.
  * "web" - changed by the matching function in web_actions.py, with the
            same choice passed in as an argument (as a web form would).
Both sides use the same random seed. After every action the two save games
must be identical, field by field.
"""

import builtins
import copy
import io
import random
from contextlib import redirect_stdout
from datetime import date, timedelta

import pytest

import todo_core as core
import web_actions as actions


def run_cli(monkeypatch, func, answers, *args):
    """Run an original menu function, typing `answers` into input()."""
    script = iter(answers)

    def fake_input(prompt=""):
        try:
            return next(script)
        except StopIteration:
            return ""                 # Enter = cancel / leave, as in the CLI
    monkeypatch.setattr(builtins, "input", fake_input)
    with redirect_stdout(io.StringIO()) as out:
        func(*args)
    return out.getvalue()


def quiet(func, *args):
    with redirect_stdout(io.StringIO()):
        return func(*args)


def fresh_world():
    game = core.new_game()
    tasks = []
    return tasks, game


def clone(tasks, game):
    return copy.deepcopy(tasks), copy.deepcopy(game)


def assert_same(cli, web):
    assert cli[0] == web[0], "task lists differ"
    assert cli[1] == web[1], "game saves differ"


# ----------------------------------------------------------------------
# Rule functions are imported, not copied, so there is nothing to compare.
# These checks pin a few values so a later edit cannot change them quietly.
# ----------------------------------------------------------------------
def test_rules_are_the_original_functions():
    assert actions.core is core
    assert core.timing_factor(1) == (1.10, "early bonus +10%")
    assert core.timing_factor(-4) == (0.50, "4+ days late (50%)")
    assert core.streak_bonus_pct(8) == 0.15
    assert core.level_for(1399) == 4 and core.level_for(1400) == 5
    assert core.chest_odds(1, boss=True) == [0, 90, 8, 2]


def test_quick_add_matches_cli(monkeypatch, clock):
    cli = fresh_world()
    web = clone(*cli)
    line = "Email Sam, small, 12/09/2026"
    run_cli(monkeypatch, core.add_task, [line], *cli)
    quiet(actions.add_task_quick, *web, line, False)
    assert_same(cli, web)
    assert cli[0][0]["size"] == "small"


def test_known_issue_single_letter_size_is_not_accepted():
    """The original prompt shows 'Email Sam, S, 12/01/2026' as the example,
    but parse_quick() accepts only 1-4 or the full size name. The port keeps
    the original behavior; this test records it so a fix is a choice."""
    assert core.parse_quick("Email Sam, S, 12/01/2026") is None
    assert core.parse_quick("Email Sam, 1, 12/01/2026")[1] == "small"


def test_guided_boss_add_matches_cli(monkeypatch, clock):
    cli = fresh_world()
    web = clone(*cli)
    run_cli(monkeypatch, core.add_task, ["Finish CTI 110", "4", "y", "2026-12-12"], *cli)
    quiet(actions.add_task, *web, "Finish CTI 110", "boss", date(2026, 12, 12), True)
    assert_same(cli, web)


def test_boss_needs_confirmation_in_both(monkeypatch, clock):
    cli = fresh_world()
    web = clone(*cli)
    run_cli(monkeypatch, core.add_task, ["Big thing, boss, 12/20/2026", "n"], *cli)
    quiet(actions.add_task_quick, *web, "Big thing, boss, 12/20/2026", False)
    assert_same(cli, web)
    assert cli[0] == []


@pytest.mark.parametrize("seed", range(40))
def test_check_off_matches_cli(monkeypatch, clock, seed):
    """40 seeds, so both crit and non-crit rolls are covered."""
    cli = fresh_world()
    for title, size, due in [("Early", "small", "2026-12-10"),
                             ("Late", "medium", "2026-12-01"),
                             ("Boss", "boss", "2026-12-08")]:
        quiet(core.commit_task, *cli, title, size, date.fromisoformat(due))
    cli[1]["streak_weeks"] = seed % 13            # vary the streak bonus
    web = clone(*cli)
    for task_id in (1, 2, 3):
        random.seed(seed)
        run_cli(monkeypatch, core.check_off, [str(task_id)], *cli)
        random.seed(seed)
        task = next(t for t in web[0] if t["id"] == task_id)
        quiet(actions.complete_task, *web, task)
        assert_same(cli, web)


# ----------------------------------------------------------------------
# A long random game: many actions over many days, compared after EVERY
# step. This covers streaks, 5th-day bonus, quests, chests, pity timer,
# shop locks, yarn cap, uncheck take-backs, and week rollover.
# ----------------------------------------------------------------------
def random_step(rng, monkeypatch, clock, cli, web):
    tasks, game = cli
    kind = rng.choice(["add", "add", "check", "check", "check", "uncheck",
                       "remove", "buy", "use", "open", "day", "day"])
    seed = rng.randrange(10**6)

    if kind == "add":
        size = rng.choice(core.SIZE_KEYS)
        due = core.today() + timedelta(days=rng.randint(-6, 10))
        line = f"Task {rng.randrange(1000)}, {size}, {due.isoformat()}"
        run_cli(monkeypatch, core.add_task, [line, "y"], *cli)
        quiet(actions.add_task_quick, *web, line, True)

    elif kind in ("check", "uncheck", "remove"):
        want_done = kind == "uncheck"
        pool = [t for t in tasks if t["done"] == want_done] if kind != "remove" else tasks
        if not pool:
            return kind
        task_id = rng.choice(pool)["id"]
        func = {"check": core.check_off, "uncheck": core.uncheck,
                "remove": core.remove_task}[kind]
        web_func = {"check": actions.complete_task, "uncheck": actions.uncheck_task,
                    "remove": actions.remove_task}[kind]
        random.seed(seed)
        run_cli(monkeypatch, func, [str(task_id), "y"], *cli)
        random.seed(seed)
        web_task = next(t for t in web[0] if t["id"] == task_id)
        quiet(web_func, *web, web_task)

    elif kind == "buy":
        number = rng.randint(1, len(actions.shop_options(game)))
        run_cli(monkeypatch, core.reward_shop, [str(number), ""], game)
        quiet(actions.buy_reward, web[1], number)

    elif kind == "use":
        if not game["inventory"]:
            return kind
        number = rng.randint(1, len(game["inventory"]))
        spent = f"{rng.uniform(0.5, 25):.2f}"
        run_cli(monkeypatch, core.use_reward, [str(number), spent, ""], game)
        quiet(actions.use_reward, web[1], number, spent)

    elif kind == "open":
        if not game["chests"]:
            return kind
        number = rng.randint(1, len(game["chests"]))
        random.seed(seed)
        run_cli(monkeypatch, core.open_chest, [str(number)], game)
        random.seed(seed)
        quiet(actions.open_chest, web[1], number)

    elif kind == "day":
        clock.advance(days=rng.choice([1, 1, 1, 2, 3, 7]))
        clock.now = clock.now.replace(hour=rng.choice([7, 8, 10, 14, 21]))
        quiet(core.roll_week, cli[1], cli[0])      # note: (game, tasks) order
        quiet(core.roll_week, web[1], web[0])
    return kind


@pytest.mark.parametrize("seed", range(25))
def test_long_random_game_matches_cli(monkeypatch, clock, seed):
    rng = random.Random(seed)
    cli = fresh_world()
    web = clone(*cli)
    # Give the player some points so the shop and chests get used.
    cli[1]["vault"] = web[1]["vault"] = rng.choice([0, 100, 400])
    seen = set()
    for step in range(150):
        kind = random_step(rng, monkeypatch, clock, cli, web)
        seen.add(kind)
        assert cli == web, f"seed {seed}, step {step}: after '{kind}' the saves differ"
    assert {"add", "check", "day"} <= seen
