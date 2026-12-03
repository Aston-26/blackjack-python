# these are not used by the game yet but will be once bets are added to hands
# each betting strategy takes in a player to access data such as their balance
# ...and then returns their bet for the next round (or split hand)

# used to test playing_strategies so we can see their profit per unit bet (EV)
def unit_bet(player):
    return 1
