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
