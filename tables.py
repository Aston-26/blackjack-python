# each strategy takes in a tuple as a key (player_value, dealer_upcard_value) and returns an action as a value (H, S, D, Ds, P)
# H means hit
# S means stand
# D means double if allowed, otherwise hit
# Ds means double if allowed, otherwise stand
# P means split (this could also be called Sp but P is more common in basic strategy tables)
# 11 represents an ace here, the logic ensures soft/hard hands are handled appropriately
# I would like to include tables for surrender but I will come back to that
# IMPORTANT - These tables are assuming all the default rules found in Rules in blackjack.py, there will be small changes depending on specific house rules

HARD_STRATEGY = {
    # Hard Totals 4 to 8 (always Hit)
    (4, 2): "H", (4, 3): "H", (4, 4): "H", (4, 5): "H", (4, 6): "H", (4, 7): "H", (4, 8): "H", (4, 9): "H", (4, 10): "H", (4, 11): "H",
    (5, 2): "H", (5, 3): "H", (5, 4): "H", (5, 5): "H", (5, 6): "H", (5, 7): "H", (5, 8): "H", (5, 9): "H", (5, 10): "H", (5, 11): "H",
    (6, 2): "H", (6, 3): "H", (6, 4): "H", (6, 5): "H", (6, 6): "H", (6, 7): "H", (6, 8): "H", (6, 9): "H", (6, 10): "H", (6, 11): "H",
    (7, 2): "H", (7, 3): "H", (7, 4): "H", (7, 5): "H", (7, 6): "H", (7, 7): "H", (7, 8): "H", (7, 9): "H", (7, 10): "H", (7, 11): "H",
    (8, 2): "H", (8, 3): "H", (8, 4): "H", (8, 5): "H", (8, 6): "H", (8, 7): "H", (8, 8): "H", (8, 9): "H", (8, 10): "H", (8, 11): "H",

    # Hard 9 (double vs 3-6 otherwise hit)
    (9, 2): "H", (9, 3): "D", (9, 4): "D", (9, 5): "D", (9, 6): "D", (9, 7): "H", (9, 8): "H", (9, 9): "H", (9, 10): "H", (9, 11): "H",

    # Hard 10 (double vs 2-9 otherwise hit)
    (10, 2): "D", (10, 3): "D", (10, 4): "D", (10, 5): "D", (10, 6): "D", (10, 7): "D", (10, 8): "D", (10, 9): "D", (10, 10): "H", (10, 11): "H",

    # Hard 11 (always double)
    (11, 2): "D", (11, 3): "D", (11, 4): "D", (11, 5): "D", (11, 6): "D", (11, 7): "D", (11, 8): "D", (11, 9): "D", (11, 10): "D", (11, 11): "D",

    # Hard 12 (stand vs 4-6 otherwise hit)
    (12, 2): "H", (12, 3): "H", (12, 4): "S", (12, 5): "S", (12, 6): "S", (12, 7): "H", (12, 8): "H", (12, 9): "H", (12, 10): "H", (12, 11): "H",

    # Hard 13 to 16 (stand vs 2-6 otherwise hit)
    (13, 2): "S", (13, 3): "S", (13, 4): "S", (13, 5): "S", (13, 6): "S", (13, 7): "H", (13, 8): "H", (13, 9): "H", (13, 10): "H", (13, 11): "H",
    (14, 2): "S", (14, 3): "S", (14, 4): "S", (14, 5): "S", (14, 6): "S", (14, 7): "H", (14, 8): "H", (14, 9): "H", (14, 10): "H", (14, 11): "H",
    (15, 2): "S", (15, 3): "S", (15, 4): "S", (15, 5): "S", (15, 6): "S", (15, 7): "H", (15, 8): "H", (15, 9): "H", (15, 10): "H", (15, 11): "H",
    (16, 2): "S", (16, 3): "S", (16, 4): "S", (16, 5): "S", (16, 6): "S", (16, 7): "H", (16, 8): "H", (16, 9): "H", (16, 10): "H", (16, 11): "H",

    # Hard 17+ (always stand)
    (17, 2): "S", (17, 3): "S", (17, 4): "S", (17, 5): "S", (17, 6): "S", (17, 7): "S", (17, 8): "S", (17, 9): "S", (17, 10): "S", (17, 11): "S",
    (18, 2): "S", (18, 3): "S", (18, 4): "S", (18, 5): "S", (18, 6): "S", (18, 7): "S", (18, 8): "S", (18, 9): "S", (18, 10): "S", (18, 11): "S",
    (19, 2): "S", (19, 3): "S", (19, 4): "S", (19, 5): "S", (19, 6): "S", (19, 7): "S", (19, 8): "S", (19, 9): "S", (19, 10): "S", (19, 11): "S",
    (20, 2): "S", (20, 3): "S", (20, 4): "S", (20, 5): "S", (20, 6): "S", (20, 7): "S", (20, 8): "S", (20, 9): "S", (20, 10): "S", (20, 11): "S",
    (21, 2): "S", (21, 3): "S", (21, 4): "S", (21, 5): "S", (21, 6): "S", (21, 7): "S", (21, 8): "S", (21, 9): "S", (21, 10): "S", (21, 11): "S"
}


SOFT_STRATEGY = {
    # Soft 12 (Ace + Ace when split is disallowed — always hit)
    (12, 2): "H", (12, 3): "H", (12, 4): "H", (12, 5): "H", (12, 6): "H", (12, 7): "H", (12, 8): "H", (12, 9): "H", (12, 10): "H", (12, 11): "H",
    
    # Soft 13 and 14 (double vs 5-6 otherwise hit)
    (13, 2): "H", (13, 3): "H", (13, 4): "H", (13, 5): "D", (13, 6): "D", (13, 7): "H", (13, 8): "H", (13, 9): "H", (13, 10): "H", (13, 11): "H",
    (14, 2): "H", (14, 3): "H", (14, 4): "H", (14, 5): "D", (14, 6): "D", (14, 7): "H", (14, 8): "H", (14, 9): "H", (14, 10): "H", (14, 11): "H",

    # Soft 15 and 16 (double vs 4-6 otherwise hit)
    (15, 2): "H", (15, 3): "H", (15, 4): "D", (15, 5): "D", (15, 6): "D", (15, 7): "H", (15, 8): "H", (15, 9): "H", (15, 10): "H", (15, 11): "H",
    (16, 2): "H", (16, 3): "H", (16, 4): "D", (16, 5): "D", (16, 6): "D", (16, 7): "H", (16, 8): "H", (16, 9): "H", (16, 10): "H", (16, 11): "H",

    # Soft 17 (double vs 3-6 otherwise hit)
    (17, 2): "H", (17, 3): "D", (17, 4): "D", (17, 5): "D", (17, 6): "D", (17, 7): "H", (17, 8): "H", (17, 9): "H", (17, 10): "H", (17, 11): "H",

    # Soft 18 (double vs 2-6 otherwise stand, stand vs 7-8, hit vs 9-A)
    (18, 2): "Ds", (18, 3): "Ds", (18, 4): "Ds", (18, 5): "Ds", (18, 6): "Ds", (18, 7): "S", (18, 8): "S", (18, 9): "H", (18, 10): "H", (18, 11): "H",

    # Soft 19+
    (19, 2): "S", (19, 3): "S", (19, 4): "S", (19, 5): "S", (19, 6): "Ds", (19, 7): "S", (19, 8): "S", (19, 9): "S", (19, 10): "S", (19, 11): "S",
    (20, 2): "S", (20, 3): "S", (20, 4): "S", (20, 5): "S", (20, 6): "S", (20, 7): "S", (20, 8): "S", (20, 9): "S", (20, 10): "S", (20, 11): "S",
    (21, 2): "S", (21, 3): "S", (21, 4): "S", (21, 5): "S", (21, 6): "S", (21, 7): "S", (21, 8): "S", (21, 9): "S", (21, 10): "S", (21, 11): "S"
}


PAIR_STRATEGY = {
    # 2s and 3s (split vs 2-7 otherwise hit)
    ("2", 2): "P", ("2", 3): "P", ("2", 4): "P", ("2", 5): "P", ("2", 6): "P", ("2", 7): "P", ("2", 8): "H", ("2", 9): "H", ("2", 10): "H", ("2", 11): "H",
    ("3", 2): "P", ("3", 3): "P", ("3", 4): "P", ("3", 5): "P", ("3", 6): "P", ("3", 7): "P", ("3", 8): "H", ("3", 9): "H", ("3", 10): "H", ("3", 11): "H",

    # 4s (split vs 5-6 otherwise hit)
    ("4", 2): "H", ("4", 3): "H", ("4", 4): "H", ("4", 5): "P", ("4", 6): "P", ("4", 7): "H", ("4", 8): "H", ("4", 9): "H", ("4", 10): "H", ("4", 11): "H",

    # 5s (never split - treat as hard 10: double vs 2-9 otherwise hit)
    ("5", 2): "D", ("5", 3): "D", ("5", 4): "D", ("5", 5): "D", ("5", 6): "D", ("5", 7): "D", ("5", 8): "D", ("5", 9): "D", ("5", 10): "H", ("5", 11): "H",

    # 6s (split vs 2-6 otherwise hit)
    ("6", 2): "P", ("6", 3): "P", ("6", 4): "P", ("6", 5): "P", ("6", 6): "P", ("6", 7): "H", ("6", 8): "H", ("6", 9): "H", ("6", 10): "H", ("6", 11): "H",

    # 7s (split vs 2-7 otherwise hit)
    ("7", 2): "P", ("7", 3): "P", ("7", 4): "P", ("7", 5): "P", ("7", 6): "P", ("7", 7): "P", ("7", 8): "H", ("7", 9): "H", ("7", 10): "H", ("7", 11): "H",

    # 8s (always split)
    ("8", 2): "P", ("8", 3): "P", ("8", 4): "P", ("8", 5): "P", ("8", 6): "P", ("8", 7): "P", ("8", 8): "P", ("8", 9): "P", ("8", 10): "P", ("8", 11): "P",

    # 9s (split vs 2-9 except 7, stand vs 7, 10, Ace)
    ("9", 2): "P", ("9", 3): "P", ("9", 4): "P", ("9", 5): "P", ("9", 6): "P", ("9", 7): "S", ("9", 8): "P", ("9", 9): "P", ("9", 10): "S", ("9", 11): "S",

    # 10s and face cards (never split - always stand)
    ("10", 2): "S", ("10", 3): "S", ("10", 4): "S", ("10", 5): "S", ("10", 6): "S", ("10", 7): "S", ("10", 8): "S", ("10", 9): "S", ("10", 10): "S", ("10", 11): "S",
    ("Jack", 2): "S",  ("Jack", 3): "S",  ("Jack", 4): "S",  ("Jack", 5): "S",  ("Jack", 6): "S",  ("Jack", 7): "S",  ("Jack", 8): "S",  ("Jack", 9): "S",  ("Jack", 10): "S",  ("Jack", 11): "S",
    ("Queen", 2): "S", ("Queen", 3): "S", ("Queen", 4): "S", ("Queen", 5): "S", ("Queen", 6): "S", ("Queen", 7): "S", ("Queen", 8): "S", ("Queen", 9): "S", ("Queen", 10): "S", ("Queen", 11): "S",
    ("King", 2): "S",  ("King", 3): "S",  ("King", 4): "S",  ("King", 5): "S",  ("King", 6): "S",  ("King", 7): "S",  ("King", 8): "S",  ("King", 9): "S",  ("King", 10): "S",  ("King", 11): "S",

    # Aces (always split)
    ("Ace", 2): "P", ("Ace", 3): "P", ("Ace", 4): "P", ("Ace", 5): "P", ("Ace", 6): "P", ("Ace", 7): "P", ("Ace", 8): "P", ("Ace", 9): "P", ("Ace", 10): "P", ("Ace", 11): "P"
}

# observed player edge at each true count from a 100M round simulation I ran using default rules from Rules
# true counts from 0 to 6, 6 represents 6 or higher, negative true counts left off as they always have a negative edge for the player (under any normal rules)
# each value is accurate to (at worst) +-0.2% at the 95% CI
# IMPORTANT - as these are from a simulation, these edges are only valid for the standard house rules
HI_LO_EDGES = {
    0: -0.0036,
    1: 0.0016,
    2: 0.0064,
    3: 0.0113,
    4: 0.0155,
    5: 0.0186,
    6: 0.0264
}

# similar warnings apply here as for HI_LO_EDGES, and this number came from an 8M round simulation with the same rules (only looking at positive edges)
# this number is consistent with standard published figures (of standard deviation, but of course var. = (s.d.)^2)
HAND_VARIANCE = 1.3
