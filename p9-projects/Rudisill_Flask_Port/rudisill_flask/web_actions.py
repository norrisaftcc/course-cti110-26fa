"""
Web actions for the Gamified To-Do List
=======================================
The original program (todo_core.py) mixes two jobs in some functions:
  1. It ASKS the player for a choice with input().
  2. It APPLIES the game rules to that choice.

A web page cannot answer input(). The browser sends the choice in a form
instead. So each function here is the second half of an original function:
the choice comes in as an argument, and the rules run the same way.

Rule of this file: no input() and no time.sleep(). Every rule, number, and
message comes from todo_core.py. The tests in tests/test_parity.py run the
original function and the function here side by side and compare results.
"""

import random
import time

import todo_core as core


# ----------------------------------------------------------------------
# ADD A TASK   (original: add_task, add_task_quick, add_task_guided)
# ----------------------------------------------------------------------
def add_task(tasks, game, title, size, due, boss_confirmed):
    """Add one task. The form gives the title, size key, and due date."""
    if size == "boss" and not boss_confirmed:
        print("No problem. Try again and pick a different size.")
        return False
    core.commit_task(tasks, game, title, size, due)   # unchanged original
    return True


def add_task_quick(tasks, game, text, boss_confirmed):
    """One-line add: 'name, size, date'. Uses the original parse_quick."""
    parsed = core.parse_quick(text)
    if parsed is None:
        print("I couldn't read that line. Example: Email Sam, S, 12/01/2026")
        return False
    title, size, due = parsed
    return add_task(tasks, game, title, size, due, boss_confirmed)


# ----------------------------------------------------------------------
# CHECK OFF   (original: check_off, everything after pick_task)
# ----------------------------------------------------------------------
def complete_task(tasks, game, task):
    E = core.E
    is_boss = task["size"] == "boss"
    base = core.SIZES[task["size"]]["points"]
    days_early = (core.to_date(task["due"]) - core.today()).days

    # Step 1: timing (Boss tasks are exempt)
    if is_boss:
        factor, timing_note = 1.0, "Boss task (no timing adjustment)"
    else:
        factor, timing_note = core.timing_factor(days_early)
    adjusted = base * factor

    # Step 2: critical hit (random!)
    crit = random.randint(1, core.CRIT_CHANCE) == 1
    multiplier = 2 if crit else 1

    # Step 3: streak bonus (Boss tasks are exempt, and it is never doubled)
    pct = 0.0 if is_boss else core.streak_bonus_pct(game["streak_weeks"])
    streak_bonus = adjusted * pct

    total = core.round_points(adjusted * multiplier + streak_bonus)

    ws = core.current_ws(game)
    before_days = len(core.active_days(game, ws))

    now_text = time.strftime("%Y-%m-%d %H:%M")
    task["done"] = True
    task["completed_on"] = core.today().isoformat()
    task["completed_at"] = now_text
    task["points_earned"] = total
    game["vault"] += total
    game["lifetime"] += total
    game["done_log"].append({
        "id": task["id"], "date": core.today().isoformat(), "due": task["due"],
        "size": task["size"], "on_time": days_early >= 0,
        "hour": core.current_hour(),
    })

    print(f"\n{E['done']} Completed: {task['title']}")
    print(f"   Base {base} pts ({core.SIZES[task['size']]['label']}) - {timing_note}")
    if crit:
        # The original pauses here for suspense. A web page shows it at once.
        print(f"   {E['crit']} CRITICAL HIT! Points doubled!")
        game["stats"]["crits"] += 1
    if streak_bonus > 0:
        print(f"   {E['streak']} Streak bonus: +{int(pct * 100)}%")
    print(f"   {E['points']} You earned {total} points!  Vault: {game['vault']}")
    print(f"   {random.choice(core.ENCOURAGEMENT)}")

    after_days = len(core.active_days(game, ws))
    if before_days < core.STREAK_ACTIVE_DAYS <= after_days:
        print(f"\n{E['party']} Streak secured for the week! "
              f"({core.STREAK_ACTIVE_DAYS} active days)")
    elif after_days > before_days and after_days < core.STREAK_ACTIVE_DAYS:
        print(f"\n{E['streak']} Active day {after_days} of "
              f"{core.STREAK_ACTIVE_DAYS} this week.")
    core.sync_fifth_day(game)

    if game["comeback_pending"]:
        game["comeback_pending"] = False
        core.award_badge(game, "comeback_kid")

    if is_boss:
        task["chest_awarded"] = True
        game["chests"].append("boss")
        print(f"\n👑 BOSS DEFEATED! {E['chest']} You earned a mystery chest!")
    core.sync_quest(game)

    core.update_level(game)
    core.check_badges(game)


# ----------------------------------------------------------------------
# UNCHECK   (original: uncheck, everything after pick_task)
# ----------------------------------------------------------------------
def uncheck_task(tasks, game, task):
    points = task["points_earned"]
    game["vault"] -= points
    game["lifetime"] = max(0, game["lifetime"] - points)
    game["done_log"] = [e for e in game["done_log"] if e["id"] != task["id"]]
    if task.get("chest_awarded") and "boss" in game["chests"]:
        game["chests"].remove("boss")
        print("↩️  The unopened Boss chest was taken back.")
    task["chest_awarded"] = False
    task["done"] = False
    task["completed_on"] = None
    task["completed_at"] = None
    task["points_earned"] = 0
    print(f"\n↩️  Unchecked: {task['title']}  (-{points} points)  Vault: {game['vault']}")
    core.sync_fifth_day(game)
    core.sync_quest(game)


# ----------------------------------------------------------------------
# REMOVE   (original: remove_task, after pick_task and the y/n question)
# ----------------------------------------------------------------------
def remove_task(tasks, game, task):
    tasks.remove(task)
    print(f"\n🗑️  Removed: {task['title']}  (removing never earns points)")


# ----------------------------------------------------------------------
# REWARD SHOP   (original: reward_shop)
# ----------------------------------------------------------------------
def shop_options(game):
    """The numbered list the original shop prints: (tier_key, reward, locked)."""
    options = []
    for tier_key in core.TIER_KEYS:
        tier = core.TIERS[tier_key]
        locked = game["level"] < tier["min_level"]
        for reward in tier["rewards"]:
            options.append((tier_key, reward, locked))
    return options


def buy_reward(game, number):
    """Buy option `number` (1-based, same numbers as the original shop)."""
    E = core.E
    options = shop_options(game)
    if not (1 <= number <= len(options)):
        print("That's not one of the numbers above.")
        return False
    tier_key, reward, locked = options[number - 1]
    tier = core.TIERS[tier_key]
    if locked:
        print(f"{E['lock']} {tier['name']} unlocks at Level {tier['min_level']}.")
        return False
    if game["vault"] < tier["cost"]:
        print(f"Not enough points yet: you need {tier['cost']} and have {game['vault']}.")
        return False
    game["vault"] -= tier["cost"]
    game["inventory"].append({"name": reward, "tier": tier_key,
                              "source": "shop",
                              "earned": core.today().isoformat()})
    print(f"\n{tier['emoji']} Bought: {reward}!  Vault: {game['vault']}")
    print("   It's in your inventory. Use it from the menu when you're ready.")
    return True


# ----------------------------------------------------------------------
# USE A REWARD   (original: use_reward)
# ----------------------------------------------------------------------
def use_reward(game, number, spent_text=""):
    """Use inventory item `number` (1-based). Yarn rewards need spent_text."""
    E = core.E
    if not (1 <= number <= len(game["inventory"])):
        return False
    item = game["inventory"][number - 1]
    spent = None
    if "yarn" in item["name"].lower():
        remaining = core.YARN_WEEKLY_CAP - game["yarn_spent"]
        if remaining <= 0:
            print(f"\n🧶 You've reached the ${core.YARN_WEEKLY_CAP:.0f} yarn limit for this "
                  f"week. Try again next week (Sunday).")
            return False
        text = spent_text.strip().replace("$", "")
        try:
            spent = round(float(text), 2)
        except ValueError:
            print("Please enter a dollar amount, like 12.50")
            return False
        if spent <= 0:
            print("Please enter an amount above $0.")
            return False
        if spent > remaining:
            print(f"That's over your remaining ${remaining:.2f} for the week.")
            return False
        game["yarn_spent"] = round(game["yarn_spent"] + spent, 2)
    game["inventory"].remove(item)
    game["claimed"].append({"name": item["name"], "tier": item["tier"],
                            "date": time.strftime("%Y-%m-%d %H:%M"),
                            "spent": spent})
    print(f"\n{E['party']} Enjoy: {item['name']}! Logged on {time.strftime('%Y-%m-%d')}.")
    return True


# ----------------------------------------------------------------------
# OPEN A CHEST   (original: open_chest, without the pause() animation)
# ----------------------------------------------------------------------
def open_chest(game, number=1):
    E = core.E
    if not game["chests"]:
        print("\nNo chests to open. Defeat a Boss task or finish a weekly quest!")
        return None
    if not (1 <= number <= len(game["chests"])):
        return None
    kind = game["chests"].pop(number - 1)
    boss = kind == "boss"
    weights = core.chest_odds(game["level"], boss)

    print(f"\n{E['chest']} Opening a {'Boss' if boss else 'weekly quest'} chest! "
          f"Today's odds (Level {game['level']}):")
    for key, w in zip(core.TIER_KEYS, weights):
        print(f"   {core.TIERS[key]['emoji']} {core.TIERS[key]['name']:<9} {w}%")
    if game["pity"] >= core.PITY_LIMIT:
        print(f"   {E['spark']} Lucky streak protection: this chest is a guaranteed Gold or better!")

    if game["pity"] >= core.PITY_LIMIT:
        tier_key = "gold"
    else:
        tier_key = random.choices(core.TIER_KEYS, weights=weights)[0]
    reward = random.choice(core.TIERS[tier_key]["rewards"])
    tier = core.TIERS[tier_key]
    if tier_key in ("gold", "platinum"):
        game["pity"] = 0
    else:
        game["pity"] += 1
    game["stats"]["chests_opened"] += 1
    game["inventory"].append({"name": reward, "tier": tier_key, "source": "chest",
                              "earned": core.today().isoformat()})
    print(f"{tier['emoji']} You got: {reward}  ({tier['name']})!")
    print("   It's in your inventory.")
    core.check_badges(game)
    return tier_key
