"""
Gamified To-Do List - Flask version
===================================
Port of Holly Rudisill's CTI 110 final project from a terminal menu to a
web page. Three layers:

  todo_core.py    The original program, UNCHANGED. All game rules live here.
  web_actions.py  The original menu actions with input() taken out.
  app.py          This file. One route for each menu choice.

The original main() loop does this for every menu choice:
    load -> roll the week -> do the action -> save
Each route below does the same steps once per web request.

The original prints its messages. The helper `capture()` catches that
printed text and shows it on the page as a message box (a "flash").

Run it:   flask --app app run      then open http://127.0.0.1:5000
"""

import io
import os
from contextlib import redirect_stdout
from datetime import timedelta

from flask import Flask, flash, redirect, render_template, request, url_for

import todo_core as core
import web_actions as actions

core.PAUSE = 0          # no suspense pauses on a web server


def create_app(test_config=None):
    app = Flask(__name__)
    data_dir = os.path.join(app.root_path, "data")
    app.config.from_mapping(
        SECRET_KEY="dev-change-me",
        TASK_FILE=os.path.join(data_dir, "gamified_tasks.json"),
        GAME_FILE=os.path.join(data_dir, "gamified_game.json"),
    )
    if test_config:
        app.config.from_mapping(test_config)
    os.makedirs(os.path.dirname(app.config["TASK_FILE"]), exist_ok=True)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def load():
        """Same start-up steps as the original main()."""
        core.TASK_FILE = app.config["TASK_FILE"]
        core.GAME_FILE = app.config["GAME_FILE"]
        game = core.load_game()
        tasks = core.load_tasks(game)
        for message in capture(core.roll_week, game, tasks):
            flash(message)
        return tasks, game

    def capture(func, *args):
        """Run func, show everything it printed as messages, return its result."""
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            result = func(*args)
        lines = [line.strip() for line in buffer.getvalue().splitlines()]
        message = "\n".join(line for line in lines if line)
        if message:
            flash(message)
        return result

    def find_task(tasks, task_id):
        for t in tasks:
            if t["id"] == task_id:
                return t
        return None

    def finish(tasks, game, endpoint="index"):
        core.save_all(tasks, game)
        return redirect(url_for(endpoint))

    def stats_view(game, tasks):
        """The numbers that the original show_stats() prints."""
        level = game["level"]
        name, emoji = core.level_info(level)
        view = {"level": level, "name": name, "emoji": emoji,
                "lifetime": game["lifetime"], "vault": game["vault"],
                "max_level": level >= len(core.LEVELS)}
        if not view["max_level"]:
            nxt = core.LEVELS[level][0]
            prev = core.LEVELS[level - 1][0]
            view["next_points"] = nxt
            view["level_pct"] = max(0, min(100, int(100 * (game["lifetime"] - prev)
                                                    / (nxt - prev))))
        view["streak_weeks"] = game["streak_weeks"]
        view["streak_pct"] = int(core.streak_bonus_pct(game["streak_weeks"]) * 100)
        view["active_days"] = len(core.active_days(game, core.current_ws(game)))
        view["quest_target"] = game["quest_target"]
        view["quest_progress"] = min(core.quest_progress(game), game["quest_target"])
        view["quest_awarded"] = game["quest_awarded"]
        view["chests"] = len(game["chests"])
        view["inventory"] = len(game["inventory"])
        view["overdue"] = len([t for t in tasks if not t["done"]
                               and core.to_date(t["due"]) < core.today()])
        return view

    def task_weeks(tasks):
        """Tasks grouped by week, like the original show_tasks()."""
        t0 = core.today()
        this_ws = core.week_start(t0)
        weeks = {}
        for t in tasks:
            weeks.setdefault(core.week_start(core.to_date(t["due"])), []).append(t)
        groups = []
        for ws in sorted(weeks):
            rows = []
            for t in sorted(weeks[ws], key=lambda x: (x["due"], x["id"])):
                due = core.to_date(t["due"])
                if t["done"]:
                    icon = core.E["done"]
                elif due < t0:
                    icon = core.E["overdue"]
                elif due == t0:
                    icon = core.E["today"]
                else:
                    icon = core.E["todo"]
                rows.append({"task": t, "icon": icon, "size": core.SIZES[t["size"]],
                             "due_text": core.fmt_date(due)})
            groups.append({
                "label": f"{core.fmt_date(ws)} - {core.fmt_date(ws + timedelta(days=6))}",
                "tag": "this week" if ws == this_ws else ("past" if ws < this_ws else ""),
                "rows": rows,
            })
        return groups

    @app.context_processor
    def shared():
        return {"E": core.E, "SIZES": core.SIZES, "SIZE_KEYS": core.SIZE_KEYS}

    # ------------------------------------------------------------------
    # Pages (menu 2 and 9)
    # ------------------------------------------------------------------
    @app.get("/")
    def index():
        tasks, game = load()
        core.save_all(tasks, game)
        return render_template("index.html", stats=stats_view(game, tasks),
                               weeks=task_weeks(tasks),
                               done=len([t for t in tasks if t["done"]]),
                               total=len(tasks))

    @app.get("/badges")
    def badges():
        tasks, game = load()
        core.save_all(tasks, game)
        rows = [{"emoji": emoji, "name": name, "desc": desc,
                 "earned": game["badges"].get(key)}
                for key, (emoji, name, desc) in core.BADGES.items()]
        return render_template("badges.html", stats=stats_view(game, tasks),
                               badges=rows, claimed=game["claimed"][-5:][::-1])

    # ------------------------------------------------------------------
    # Task actions (menu 1, 3, 4, 5)
    # ------------------------------------------------------------------
    @app.post("/tasks/add")
    def add():
        tasks, game = load()
        boss_ok = request.form.get("boss_confirm") == "y"
        quick = request.form.get("quick", "").strip()
        if quick:
            capture(actions.add_task_quick, tasks, game, quick, boss_ok)
            return finish(tasks, game)
        title = request.form.get("title", "").strip()
        size = request.form.get("size", "")
        due = core.parse_date(request.form.get("due", ""))
        if not title:
            flash("Please type a task name.")
        elif size not in core.SIZES:
            flash("Please pick a size.")
        elif due is None:
            flash("I couldn't read that date. Example: 2026-12-04")
        else:
            capture(actions.add_task, tasks, game, title, size, due, boss_ok)
        return finish(tasks, game)

    def task_action(task_id, func, want_done):
        tasks, game = load()
        task = find_task(tasks, task_id)
        if task is None or task["done"] != want_done:
            flash("That task is not available for this action.")
        else:
            capture(func, tasks, game, task)
        return finish(tasks, game)

    @app.post("/tasks/<int:task_id>/check")
    def check(task_id):
        return task_action(task_id, actions.complete_task, want_done=False)

    @app.post("/tasks/<int:task_id>/uncheck")
    def uncheck(task_id):
        return task_action(task_id, actions.uncheck_task, want_done=True)

    @app.post("/tasks/<int:task_id>/remove")
    def remove(task_id):
        tasks, game = load()
        task = find_task(tasks, task_id)
        if task is None:
            flash("That task is not on your list.")
        else:
            capture(actions.remove_task, tasks, game, task)
        return finish(tasks, game)

    # ------------------------------------------------------------------
    # Rewards (menu 6, 7, 8)
    # ------------------------------------------------------------------
    @app.get("/shop")
    def shop():
        tasks, game = load()
        core.save_all(tasks, game)
        tiers = []
        number = 0
        for tier_key in core.TIER_KEYS:
            tier = core.TIERS[tier_key]
            items = []
            for reward in tier["rewards"]:
                number += 1
                items.append({"number": number, "name": reward})
            tiers.append({"tier": tier, "items": items,
                          "locked": game["level"] < tier["min_level"],
                          "afford": game["vault"] >= tier["cost"]})
        return render_template("shop.html", stats=stats_view(game, tasks),
                               tiers=tiers, game=game)

    @app.post("/shop/buy")
    def buy():
        tasks, game = load()
        capture(actions.buy_reward, game, request.form.get("number", type=int, default=0))
        return finish(tasks, game, "shop")

    @app.get("/inventory")
    def inventory():
        tasks, game = load()
        core.save_all(tasks, game)
        items = [{"number": i, "item": item, "tier": core.TIERS[item["tier"]],
                  "yarn": "yarn" in item["name"].lower()}
                 for i, item in enumerate(game["inventory"], start=1)]
        chests = [{"number": i,
                   "label": "Boss chest" if kind == "boss" else "Weekly quest chest"}
                  for i, kind in enumerate(game["chests"], start=1)]
        return render_template("inventory.html", stats=stats_view(game, tasks),
                               items=items, chests=chests,
                               yarn_left=core.YARN_WEEKLY_CAP - game["yarn_spent"])

    @app.post("/inventory/use")
    def use():
        tasks, game = load()
        capture(actions.use_reward, game, request.form.get("number", type=int, default=0),
                request.form.get("spent", ""))
        return finish(tasks, game, "inventory")

    @app.post("/chests/open")
    def open_chest():
        tasks, game = load()
        capture(actions.open_chest, game, request.form.get("number", type=int, default=1))
        return finish(tasks, game, "inventory")

    return app


app = create_app()
