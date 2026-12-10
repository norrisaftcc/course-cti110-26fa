# Gamified To-Do List – Flask port

Original program: Holly Rudisill, CTI 110 final project (`finalProject_RudisillHolly.py`, 12/01/2026).
This folder moves that program from a terminal menu to a web page. The game rules do not change.

## Run it

```
pip install flask pytest
flask --app app run
```

Open http://127.0.0.1:5000 in a browser.

Run the tests:

```
python -m pytest -q
```

## How the port is built

The port has three layers. Each layer has one job.

| File | Job | Changed from the original? |
|---|---|---|
| `todo_core.py` | All game rules: points, streaks, levels, badges, chests, saving. | **No.** It is the original file, renamed. |
| `web_actions.py` | The menu actions (check off, buy, open chest, and so on). | **Yes, a little.** The `input()` questions are removed. The choice comes in as an argument. |
| `app.py` + `templates/` | Web pages and forms. One route for each menu choice. | **New.** This replaces `main()`, `show_tasks()`, and `show_stats()`. |

### Step 1: Find the input and output

A terminal program talks to the player with `input()` and `print()`. A web page cannot use `input()`. The browser sends the answer in a form.

Some original functions do two jobs. `check_off()` does this:

1. It asks which task (`pick_task()` calls `input()`).
2. It applies the scoring rules to that task.

### Step 2: Split the two jobs

`web_actions.complete_task(tasks, game, task)` is part 2 of `check_off()`, with no change to the rules. The web route does part 1: it reads the task number from the URL.

The same split is used for `uncheck`, `remove_task`, `reward_shop`, `use_reward`, `open_chest`, and `add_task`.

### Step 3: Keep the printed messages

The original prints messages such as "CRITICAL HIT!" and "BADGE UNLOCKED". The port does not rewrite these messages. The helper `capture()` in `app.py` catches the printed text and shows it on the page.

### Step 4: Keep the save files

The web version reads and writes the same two JSON files. A player can use the terminal version and the web version on the same save.

### Step 5: Prove that the rules did not change

`tests/test_parity.py` runs the original function and the web function side by side:

* The original gets its answers from a script that types into `input()`.
* The web function gets the same answer as an argument.
* Both use the same random seed and the same fixed clock.
* After each action, the two save games must be equal, field by field.

The long test plays 25 random games of 150 actions each over many simulated days. It covers streaks, the 5th-day bonus, quests, chests, the pity timer, shop locks, the yarn cap, and week rollover.

`tests/test_app.py` uses the Flask test client to check each web page.

## What is different on the web

| Terminal | Web |
|---|---|
| Numbered menu, 0–9 | Links and buttons |
| `pause()` before chest results | Results show at once (no `time.sleep` on a server) |
| "Remove? (y/n)" | Browser confirm box |
| Boss "Still a Boss? (y/n)" | Check box on the add form |
| Save on each menu choice | Save on each web request |

## Known issue in the original (kept on purpose)

The quick-add prompt shows the example `Email Sam, S, 12/01/2026`. But `parse_quick()` accepts only `1`–`4` or the full size name (`small`). The letter `S` falls through to the guided add. The port keeps this behavior, because a port must not change the rules. The test `test_known_issue_single_letter_size_is_not_accepted` records it. To fix it, change `parse_quick()` in `todo_core.py`. Both versions then get the fix.

## Limits

This is a one-player app, the same as the original. All browsers that open it share one save. Do not put it on a public server without adding log-in and per-user saves.
