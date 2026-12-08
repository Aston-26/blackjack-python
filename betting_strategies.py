import math
from tables import HI_LO_EDGES, HAND_VARIANCE

# each betting strategy takes in a player to access data such as their balance and then returns their bet for the next round

# used to test playing_strategies so we can see their profit per unit bet (which is the definition of edge)
# hence it can be used to directly compare playing strategies
def unit_bet(player):
    return 1


def constant_bet(player, amount):
    return amount


def percentage_bet(player, percentage):
    return player.balance * percentage


def martingale_bet(player, base_bet):
    if player.last_round_payout < 0:
        return player.last_bet * 2
    else:
        return base_bet


def hi_lo_bet(player, base_bet):
    # rounding down, generally what a counter would do (at least for this simple test)
    true_count = int(player.true_count)

    # these bet sizes are just what I found online in basic counting, they are likely not the true optimal bet sizes
    # I think part of the reason they are not truly optimal sizes is that casinos will back off a player changing their bet spread too much
    if true_count <= 1:
        return base_bet
    elif true_count == 2:
        return base_bet * 4
    elif true_count == 3:
        return base_bet * 8
    else:
        return base_bet * 12


# IMPORTANT - These bets are only valid with the standard rules in the Rules class
# see README (when updated) for information as to why this is the case
def kelly_bet(player, fraction):
    true_count = math.floor(player.true_count)

    # no player edge at true count <= 0 (under standard rules) so return 0 for don't bet (which place_bet will raise to the table minimum if necessary)
    if true_count < 0:
        return 0
    elif true_count > 6:
        true_count = 6

    edge = HI_LO_EDGES[true_count]
    if edge <= 0:
        return 0
    else:
        # edge / variance is a standard approximation for the kelly criterion when there is a small-edge, like here
        # see README (when updated) for more information about this formula
        return round(fraction * edge / HAND_VARIANCE * player.balance)
