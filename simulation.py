from blackjack import Game, Player, Rules
from playing_strategies import never_bust_strategy, basic_strategy
from betting_strategies import unit_bet, hi_lo_bet, kelly_bet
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
# ideas to add when possible - number of simulations, blackjack payout etc.


def unit_bet_player(strategy, rules, num_hands):
    # the most a player can lose in one round is every hand doubled and lost, so this balance can never run out
    starting_balance = rules.max_hands * 2 * num_hands
    return Player(strategy, unit_bet, starting_balance)


def hi_lo_unit_bet(player):
    return hi_lo_bet(player, 1)


def half_kelly_bet(player):
    return kelly_bet(player, 0.5)


def full_kelly_bet(player):
    return kelly_bet(player, 1)


def counting_player(strategy, rules, num_hands):
    # see unit_bet_player for similar logic on why I chose this number, this balance can never run out
    starting_balance = 12 * rules.max_hands * 2 * num_hands
    return Player(strategy, hi_lo_unit_bet, starting_balance)


def simulate(player, rules, num_hands=NUMBER_OF_HANDS):
    game = Game(rules, player, True)
    total_payout = 0
    total_bet = 0
    rounds_played = 0

    # consider a dedicated dataclass instead of a dictionary as I add support for tracking more metrics
    results = { "Player": 0,
            "Dealer": 0,
            "Push": 0 }

    for _ in range(num_hands):
        if player.balance <= 0:
            break

        round_results = game.play_round()
        total_payout += player.last_round_payout
        total_bet += player.last_bet
        rounds_played += 1

        for outcome in round_results:
            if outcome == "Player":
                results["Player"] += 1
            elif outcome == "Dealer":
                results["Dealer"] += 1
            else:
                results["Push"] += 1

    # logically these print statements probably dont belong here so I will move them later
    print(f"Rounds played: {rounds_played}")
    print(f"Total hands played: {sum(results.values())}") # every hand adds 1 to exactly one outcome, so the total is the sum of all outcomes
    print(f"Observed house edge: {-100 * total_payout / total_bet:.2f}%")
    print(f"Final balance: {player.balance}")
    return results


if __name__ == "__main__":
    
    # small test
    player = unit_bet_player(basic_strategy, SIMULATION_GAME_RULES, NUMBER_OF_HANDS)
    results = simulate(player, SIMULATION_GAME_RULES)

    print("-" * 27)
    for key, pair in results.items():
        print(f"{key}: {pair}")

    print("-" * 27)
    counter = counting_player(basic_strategy, SIMULATION_GAME_RULES, NUMBER_OF_HANDS)
    results = simulate(counter, SIMULATION_GAME_RULES)
