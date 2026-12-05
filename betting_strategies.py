# each betting strategy takes in a player to access data such as their balance
# ...and then returns their bet for the next round (or split hand)

# used to test playing_strategies so we can see their profit per unit bet (EV)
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
