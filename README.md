# Blackjack & Simulation
My implementation of Blackjack in Python. It can play Blackjack in the command line or simulate millions of rounds with different house rules, playing strategies and betting strategies, including Hi-Lo card counting and Kelly criterion bet sizing.

## Motivation
I initally developed this as a personal project to practice writing clear and well structured object-oriented code. As I kept going, writing and observing simulations was very interesting, so I kept adding more and it has become a project where I learnt a lot about large scale simulations, convergence of observed results to true values, monte carlo approximations, and much more. Please see ANALYSIS.md for a full breakdown of what I found.

## Motivation
I initially started this as a personal project to practise writing clear and well structured object-oriented code. Once I could simulate games, comparing the observed results to the expected values became the most interesting part. When my win/loss numbers didn't match the expected values, it led me to find small logic bugs in my code, and from there the project grew into card counting, bet sizing and bankroll risk. Along the way I learnt a lot about large scale Monte Carlo simulations, how observed results converge to their true values, and how to tell a real edge from random noise.

## Key findings
- Basic strategy house edge of 0.64% ± 0.02% (95% CI) over 100M rounds, matching published figures for these rules
- Hi-Lo card counting with a 1 to 12 bet spread turns this into a +0.39% ± 0.04% player edge, as the player edge rises by roughly 0.5% per true count
- Even with an edge the variance is huge, it takes approximately 170,000 rounds (about 1,700 hours) before expected profit outweighs one standard deviation
- Simulated risk of ruin matched the analytical formula (30.8% vs 31.9% for a 1,000 unit bankroll)
- Half Kelly bet sizing gave 84% of full Kellys median profit with a quarter of its risk of ruin (2.2% vs 9.0%)
(see [ANALYSIS.md](ANALYSIS.md) for more finding and in-depth analysiis)

All results use the default rules: 6 decks, 75% penetration, dealer hits soft 17, 3:2 blackjack.

## Features
- Game: Full command line support to just play blackjack yourself
- Rules: Rules can be changed in the Rules class easily, with the default values being the most common casino rules (see bottom of key findings above)
- Simulation: Can be played for any number of rounds, displays house edge as well as win, loss and push counts
- Card Counting: The Hi-Lo card counting system is implemented, and be ran in a simulation (found in betting_strategies.py with a 1 to 12 bet spread)
- Playing strategies: Support for automatic running of basic strategy and a simple never bust strategy
- Betting strategies: Support for automatic running of many betting strategies, like kelly bets, martingale bets, 1 to 12 bet spread for Hi-Lo counting and more

## How to run
- `python blackjack.py` to play in the command line
- `python simulation.py` to run a simulation, the rules and strategies can be changed in its `__main__`
- (No libraries needed currently)

## Project structure
- `blackjack.py` - the game itself (cards, shoe, hands, player, dealer, rules and game logic)
- `simulation.py` - runs simulations and displays the results
- `playing_strategies.py` - strategies that decide each move (basic strategy, never bust)
- `betting_strategies.py` - strategies that decide each bet (flat, percentage, martingale, Hi-Lo, Kelly)
- `tables.py` - basic strategy tables, and the edge by true count used for Kelly betting

## Limitations
(A snippet of ANALYSIS.md)
- Counting is perfect (no mistakes, and the dealer's hole card is counted as soon as it is dealt, which although barely affecting edge is only in EU casinos typically)
- No playing deviations, insurance or surrender in the basic strategy tables (only affects card counting, and only slightly)
- Basic strategy tables and Kelly edges are only valid for the default rules
- No pit boss! Good luck counting cards for even two hours without being backed off (there are plenty of youtube videos if you want to see how long it takes a counter on average to get backed off)

## Next steps
- Add graphs of results using Matplotlib
- Add SimulationSettings class including a seed for repeatable results
- Add Results class with built-in support to calculate many metrics easily
- Add deviations to tables.py or in playing_strategies.py, they change edge about 0.1-0.2% for Hi-Lo counting
- Add another better counting system (maybe Zen count)