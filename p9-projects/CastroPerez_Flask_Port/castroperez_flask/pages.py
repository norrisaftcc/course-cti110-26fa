"""
TeleWETJ page data
==================
COLORS and build_wetj47_pages() are copied WORD FOR WORD from Jesus Castro
Perez's original program (original_tkinter.py). They hold no tkinter code,
so the web version can use them as they are.

Do not edit this block by hand. tests/test_parity.py checks that it still
matches the original file line for line.
"""

COLORS = {
    "black":   "#000000",
    "red":     "#FF0000",
    "green":   "#00FF00",
    "yellow":  "#FFFF00",
    "blue":    "#0000FF",
    "magenta": "#FF00FF",
    "cyan":    "#00FFFF",
    "white":   "#FFFFFF",
}


def build_wetj47_pages():
    """Creates 200 Teletext pages (100 to 299) for WETJ-47 / Channel 47 Studios."""
    pages = {
        100: {
            "fastext": (101, 150, 200, 250),
            "lines": [
                (2, 0, "  W E T J - 4 7   T E L E W E T J  100  ", "yellow", "blue"),
                (3, 0, "  CHANNEL 47 STUDIOS * WE CAN DO STRONG ", "cyan", "blue"),
                (5, 0, "MAIN DIRECTORY (PAGES 100 - 299)", "yellow", "black"),
                (6, 0, "▀" * 40, "red", "black"),
                (8, 0, "101  Fayetteville Local News", "white", "black"),
                (9, 0, "120  NC & SC Statewide News", "cyan", "black"),
                (10, 0, "150  WETJ-47 & TBVZ Program Schedule", "yellow", "black"),
                (11, 0, "200  Sports Hub (Marksmen/Canes/More)", "green", "black"),
                (12, 0, "201  Fayetteville Marksmen Schedule", "white", "black"),
                (13, 0, "202  Carolina Hurricanes Schedule", "cyan", "black"),
                (14, 0, "203  Fayetteville Woodpeckers Sched", "white", "black"),
                (15, 0, "204  Carolina Panthers Schedule", "cyan", "black"),
                (16, 0, "250  Gaming, Mascots & PVZ/FNAF", "magenta", "black"),
                (17, 0, "280  Fayetteville & Carolinas Weather", "white", "black"),
                (18, 0, "299  Channel 47 Studios Credits", "yellow", "black"),
                (20, 0, "▀" * 40, "cyan", "black"),
                (21, 0, "Type 100-299 or click Fastext below.", "green", "black"),
            ],
        },
        101: {
            "fastext": (120, 150, 200, 100),
            "lines": [
                (2, 0, "  W E T J - 4 7   L O C A L   N E W S   ", "white", "red"),
                (5, 0, "FAYETTEVILLE & CUMBERLAND COUNTY", "yellow", "black"),
                (7, 0, "* WETJ-47 Teletext Launches in 4:3!", "white", "black"),
                (8, 0, "  200 pages of local news, schedules,", "cyan", "black"),
                (9, 0, "  and Carolinas sports coverage.", "cyan", "black"),
                (11, 0, "* Crown Complex & Downtown Events", "white", "black"),
                (12, 0, "  Marksmen hockey & Segra Stadium", "white", "black"),
                (13, 0, "  updates on WETJ-47 Sports.", "white", "black"),
                (15, 0, "* FTCC & FSU Campus Bulletins", "white", "black"),
                (17, 0, "▀" * 40, "red", "black"),
                (19, 0, "Press Red (120) for NC/SC State News", "yellow", "black"),
            ],
        },
        120: {
            "fastext": (150, 200, 280, 100),
            "lines": [
                (2, 0, "  W E T J - 4 7   N C  &  S C   N E W S ", "yellow", "blue"),
                (5, 0, "NORTH & SOUTH CAROLINA HEADLINES", "cyan", "black"),
                (7, 0, "NORTH CAROLINA:", "yellow", "black"),
                (8, 0, "* Sandhills & Triangle infrastructure", "white", "black"),
                (9, 0, "  and winter travel advisories.", "white", "black"),
                (11, 0, "SOUTH CAROLINA:", "yellow", "black"),
                (12, 0, "* Upstate, Midlands & Grand Strand", "white", "black"),
                (13, 0, "  regional news & coastal updates.", "white", "black"),
                (15, 0, "▀" * 40, "blue", "black"),
                (17, 0, "121  Raleigh / Charlotte Briefings", "cyan", "black"),
                (18, 0, "122  Columbia / Charleston Reports", "cyan", "black"),
            ],
        },
        150: {
            "fastext": (151, 200, 250, 100),
            "lines": [
                (2, 0, "  W E T J - 4 7   S C H E D U L E  150  ", "black", "cyan"),
                (5, 0, "TONIGHT ON WETJ & TBVZ (@wetj47)", "yellow", "black"),
                (7, 0, "08:00  WETJ Morning Fayetteville News", "white", "black"),
                (8, 0, "10:00  Gaming Block: FNAF & PVZ Clips", "green", "black"),
                (9, 0, "12:00  Marksmen Mascot Moments", "cyan", "black"),
                (10, 0, "15:00  M.A.D to Marky TV Special", "yellow", "black"),
                (11, 0, "18:00  WETJ-47 NC/SC News & Weather", "white", "black"),
                (12, 0, "20:00  Idents & Tonights of WETJ/TBVZ", "magenta", "black"),
                (13, 0, "21:30  Woodpecker Moments Showcase", "green", "black"),
                (14, 0, "23:00  Channel 47 Studios Overnight", "cyan", "black"),
                (16, 0, "▀" * 40, "cyan", "black"),
                (18, 0, "Watch: youtube.com/@wetj47", "yellow", "black"),
            ],
        },
        200: {
            "fastext": (201, 202, 203, 204),
            "lines": [
                (2, 0, "  W E T J - 4 7   S P O R T S   200     ", "black", "green"),
                (5, 0, "CAROLINAS SPORTS SCHEDULE DIRECTORY", "yellow", "black"),
                (7, 0, "201  Fayetteville Marksmen (SPHL)", "white", "black"),
                (9, 0, "202  Carolina Hurricanes (NHL)", "cyan", "black"),
                (11, 0, "203  Fayetteville Woodpeckers (MiLB)", "white", "black"),
                (13, 0, "204  Carolina Panthers (NFL)", "cyan", "black"),
                (16, 0, "▀" * 40, "green", "black"),
                (18, 0, "Use Fastext buttons below to jump", "yellow", "black"),
                (19, 0, "straight to each team's schedule!", "yellow", "black"),
            ],
        },
        201: {
            "fastext": (202, 203, 204, 200),
            "lines": [
                (2, 0, "  F A Y E T T E V I L L E  M A R K S M E N", "yellow", "blue"),
                (5, 0, "SPHL HOCKEY SCHEDULE & MASCOT DESK", "cyan", "black"),
                (7, 0, "FRI  7:00 PM  vs. Roanoke Rail Yard", "white", "black"),
                (8, 0, "SAT  6:00 PM  vs. Macon Mayhem", "white", "black"),
                (9, 0, "SUN  3:00 PM  at Knoxville Ice Bears", "cyan", "black"),
                (11, 0, "HOME ARENA: Crown Coliseum", "green", "black"),
                (13, 0, "▀" * 40, "blue", "black"),
                (15, 0, "Catch Marksmen Mascot Moments on", "yellow", "black"),
                (16, 0, "WETJ-47 (@wetj47)!", "yellow", "black"),
            ],
        },
        202: {
            "fastext": (203, 204, 200, 201),
            "lines": [
                (2, 0, "  C A R O L I N A   H U R R I C A N E S ", "white", "red"),
                (5, 0, "NHL HOCKEY UPCOMING SCHEDULE", "yellow", "black"),
                (7, 0, "THU  7:00 PM  vs. NY Rangers (Lenovo)", "white", "black"),
                (8, 0, "SAT  7:00 PM  vs. Tampa Bay Lightning", "white", "black"),
                (9, 0, "TUE  7:30 PM  at Washington Capitals", "cyan", "black"),
                (11, 0, "HOME ARENA: Lenovo Center, Raleigh", "green", "black"),
                (13, 0, "▀" * 40, "red", "black"),
                (15, 0, "Full Canes scores on WETJ Sports!", "yellow", "black"),
            ],
        },
        203: {
            "fastext": (204, 200, 201, 202),
            "lines": [
                (2, 0, "  W O O D P E C K E R S   B A S E B A L L", "yellow", "red"),
                (5, 0, "FAYETTEVILLE WOODPECKERS (SEGRA)", "cyan", "black"),
                (7, 0, "SERIES 1:  vs. Carolina Mudcats", "white", "black"),
                (8, 0, "SERIES 2:  vs. Down East / Hub City", "white", "black"),
                (9, 0, "SERIES 3:  at Myrtle Beach Pelicans", "cyan", "black"),
                (11, 0, "HOME BALLPARK: Segra Stadium, NC", "green", "black"),
                (13, 0, "▀" * 40, "yellow", "black"),
                (15, 0, "Watch Woodpecker Moments on WETJ-47!", "yellow", "black"),
            ],
        },
        204: {
            "fastext": (200, 201, 202, 203),
            "lines": [
                (2, 0, "  C A R O L I N A   P A N T H E R S   204", "white", "blue"),
                (5, 0, "NFL FOOTBALL SCHEDULE (CHARLOTTE)", "cyan", "black"),
                (7, 0, "SUN  1:00 PM  vs. Atlanta Falcons", "white", "black"),
                (8, 0, "SUN  1:00 PM  at Tampa Bay Buccaneers", "cyan", "black"),
                (9, 0, "SUN  4:25 PM  vs. New Orleans Saints", "white", "black"),
                (11, 0, "STADIUM: Bank of America Stadium", "green", "black"),
                (13, 0, "▀" * 40, "blue", "black"),
                (15, 0, "Keep Pounding! Updates on WETJ-47.", "yellow", "black"),
            ],
        },
        250: {
            "fastext": (280, 100, 150, 200),
            "lines": [
                (2, 0, "  W E T J - 4 7   G A M I N G  &  P V Z ", "yellow", "magenta"),
                (5, 0, "CHANNEL 47 STUDIOS ORIGINALS", "cyan", "black"),
                (7, 0, "* Five Nights at Freddy's (FNAF) Clips", "white", "black"),
                (8, 0, "* Plants vs. Zombies (PVZ / GW / BFN)", "green", "black"),
                (9, 0, "* Yeti & Mascot Funny Moments", "white", "black"),
                (10, 0, "* Idents & Tonights of WETJ and TBVZ", "yellow", "black"),
                (12, 0, "▀" * 40, "magenta", "black"),
                (14, 0, "Road to 20K Subscribers on YouTube!", "cyan", "black"),
                (15, 0, "Subscribe: youtube.com/@wetj47", "green", "black"),
            ],
        },
        280: {
            "fastext": (299, 100, 101, 120),
            "lines": [
                (2, 0, "  W E T J - 4 7   W E A T H E R  280  ", "yellow", "blue"),
                (5, 0, "FAYETTEVILLE & CAROLINAS FORECAST", "cyan", "black"),
                (7, 0, "FAYETTEVILLE:  Mostly Sunny    58F", "yellow", "black"),
                (8, 0, "RALEIGH / NC:  Partly Cloudy   55F", "white", "black"),
                (9, 0, "CHARLOTTE:     Clear & Mild    59F", "white", "black"),
                (10, 0, "COLUMBIA / SC: Sunny & Dry     63F", "green", "black"),
                (12, 0, "▀" * 40, "blue", "black"),
                (14, 0, "Updated by WETJ-47 Weather Center.", "cyan", "black"),
            ],
        },
        299: {
            "fastext": (100, 101, 150, 200),
            "lines": [
                (2, 0, "  W E T J - 4 7   C R E D I T S  299  ", "yellow", "blue"),
                (5, 0, "CHANNEL 47 STUDIOS (2026)", "cyan", "black"),
                (7, 0, "Station:  WETJ-47 / TBVZ / Marky TV", "white", "black"),
                (8, 0, "Location: Fayetteville, NC", "white", "black"),
                (9, 0, "YouTube:  youtube.com/@wetj47", "green", "black"),
                (10, 0, "Motto:    WE CAN DO STRONG!", "yellow", "black"),
                (12, 0, "▀" * 40, "red", "black"),
                (14, 0, "(c) 2026 Channel 47 Studios.", "white", "black"),
            ],
        },
    }
    for p in range(100, 300):
        if p in pages:
            continue
        if p < 120:
            section, bg, fg = "LOCAL NEWS", "red", "white"
        elif p < 150:
            section, bg, fg = "NC/SC NEWS", "blue", "yellow"
        elif p < 200:
            section, bg, fg = "TV SCHEDULE", "cyan", "black"
        elif p < 250:
            section, bg, fg = "WETJ SPORTS", "green", "black"
        elif p < 280:
            section, bg, fg = "PVZ & GAMING", "magenta", "yellow"
        else:
            section, bg, fg = "WEATHER & INFO", "blue", "yellow"
        prev_p = p - 1 if p > 100 else 299
        next_p = p + 1 if p < 299 else 100
        pages[p] = {
            "fastext": (next_p, prev_p, 100, 150),
            "lines": [
                (2, 0, f"  W E T J - 4 7   {section:<14} {p}  ", fg, bg),
                (5, 0, f"TELEWETJ BROADCAST - PAGE {p} OF 299", "yellow", "black"),
                (7, 0, f"Section: {section}", "cyan", "black"),
                (9, 0, "Channel 47 Studios * Fayetteville, NC", "white", "black"),
                (10, 0, "Watch at: youtube.com/@wetj47", "green", "black"),
                (12, 0, "▀" * 40, bg, "black"),
                (14, 0, f"Red ({next_p})    -> Next Page", "red", "black"),
                (15, 0, f"Green ({prev_p})  -> Previous Page", "green", "black"),
                (16, 0, "Yellow (100) -> Main Index", "yellow", "black"),
                (17, 0, "Cyan (150)   -> TV Schedules", "cyan", "black"),
            ],
        }
    return pages
