from blackjack import Game, Player, Rules
from playing_strategies import never_bust_strategy, basic_strategy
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


def simulate(strategy, rules, num_hands=NUMBER_OF_HANDS):
    player = Player(strategy)
    game = Game(rules, player, True)
    total_payout = 0

    # consider a dedicated dataclass instead of a dictionary as I add support for tracking more metrics
    results = { "Player": 0,
            "Dealer": 0,
            "Push": 0 }

    for _ in range(num_hands):
        round_results = game.play_round()
        total_payout += player.last_round_payout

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
    print(f"House edge: {-100 * total_payout / num_hands:.2f}%")
    return results


if __name__ == "__main__":
    
    # small test
    results = simulate(basic_strategy, SIMULATION_GAME_RULES)

    for key, pair in results.items():
        print(f"{key}: {pair}")
