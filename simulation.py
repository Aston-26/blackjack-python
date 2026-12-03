from blackjack import Game, Player, Rules
from tables import HARD_STRATEGY, SOFT_STRATEGY, PAIR_STRATEGY
# import matplotlib - do this when ready to add graphs

# simulation settings (can probably be a class when bankroll is added)
NUMBER_OF_HANDS = 100000

# rules used for each game in the simulation, see the Rules class in blackjack.py for what each rule means
SIMULATION_GAME_RULES = Rules(
    decks_in_shoe=2,
    penetration=0.75,
    max_hands=4,
    hit_on_S17=True,
    hit_split_aces=False
)
# ideas to add when necessary - initial balance, bet amount, number of simulations, blackjack payout etc.


def never_bust_strategy(hand, dealer_upcard): # dealer_upcard will not be used, but for best OOP practices the main program should not be changed to check if the strategy being used requires this information or not
    score = hand.calculate_score()

    if hand.is_soft:
        if score >= 18: # You cannot bust when hitting on a soft hand, but hitting on a soft hand >= 18 reduces expected value
            return "stand"
    else:
        if score > 11:
            return "stand"
        
    return "hit"


def basic_strategy(hand, dealer_upcard): # this function returns the mathematically optimal move every time
    dealer_card_value = dealer_upcard.get_card_value()

    if hand.is_pair() and hand.allow_split and PAIR_STRATEGY[(hand.cards[0].rank, dealer_card_value)] == "P":
        return "split" # only considering splitting here, all cases where we hit/stand on a pair are handled later

    if hand.is_soft:
        score = hand.calculate_score()
        action = SOFT_STRATEGY[(score, dealer_card_value)]

        if action == "S":
            return "stand"
        elif action == "H":
            return "hit"
        elif action == "D":
            if len(hand.cards) == 2:
                return "double"
            else:
                return "hit"
        elif action == "Ds":
            if len(hand.cards) == 2:
                return "double"
            else:
                return "stand"
        else: # safety net error message as an action for hard hands should always be S, H, D or Ds
                    print("Unexpected action given in soft hand action")

    else: # the hand is hard so we use HARD_STRATEGY
        # these two checks ensure we dont accidentally pass any out of range scores to the dictonary and cause a key error
        # technically this means the dictionary can be made shorter for HARD_STRATEGY, but for completeness incase it is used later I will leave those cases
        score = hand.calculate_score()
        if score >= 17:
            return "stand"
        elif score <= 8:
            return "hit"
        
        action = HARD_STRATEGY[(score, dealer_card_value)]
        if action == "S":
            return "stand"
        elif action == "H":
            return "hit"
        elif action == "D":
            if len(hand.cards) == 2:
                return "double"
            else:
                return "hit"
        else: # safety net error message as an action for hard hands should always be S, H or D (not Ds)
            print("Unexpected action given in hard hand action")



def simulate(strategy, rules, num_hands=NUMBER_OF_HANDS):
    player = Player(strategy)
    game = Game(rules, player, True)

    # consider a dedicated dataclass instead of a dictionary as I add support for tracking more metrics
    results = { "Player": 0,
            "Dealer": 0,
            "Push": 0 }

    for _ in range(num_hands):
        round_results = game.play_round()

        for outcome in round_results:
            if outcome == "Player":
                results["Player"] += 1
            elif outcome == "Dealer":
                results["Dealer"] += 1
            else:
                results["Push"] += 1

    # logically these print statements probably dont belong here so I will move them late
    print(f"Rounds played: {num_hands}")
    print(f"Total hands played: {sum(results.values())}") # every hand adds 1 to exactly one outcome, so the total is the sum of all outcomes
    return results


# small test
results = simulate(basic_strategy, SIMULATION_GAME_RULES)

for key, pair in results.items():
    print(f"{key}: {pair}")
