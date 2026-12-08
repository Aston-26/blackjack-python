# Analysis of results

## 1. Method
Everything here comes from simulating rounds with the game in this repo, using the default rules (6 decks, 75% penetration, dealer hits soft 17, blackjack pays 3:2) and basic strategy, unless stated otherwise.

### Modelling a round
Let $X$ be a random variable representing the profit from betting 1 unit on a single round. Its mean $\mu$ is the player's edge (so the house edge is $-\mu$), and its standard deviation $\sigma$ came out as 1.159 units over 100M rounds.

A single round has a discrete distribution but it is bounded, as the most you can win or lose in one round is 8 units under the default rules (4 split hands, all doubled), so $\mu$ and $\sigma$ are finite, which the central limit theorem below relies on.

### Why the normal distribution works
The central limit theorem says the average of many independent samples is approximately normal, whatever a single sample looks like. Rounds in the same shoe aren't independent since they share cards, but every shoe is reshuffled, so the average over millions of independent shoes is still approximately normal, with standard deviation $\sigma/\sqrt{n}$ (checked below).

### The confidence interval
Since 95% of a normal distribution lies within 1.96 standard deviations of its mean, the simulated average $\bar{X}$ lands within $1.96\,\sigma/\sqrt{n}$ of the true edge $\mu$ 95% of the time. Flipping that round gives the interval

```math
\bar{X} \pm 1.96\,\frac{\sigma}{\sqrt{n}}
```

where $\bar{X}$ is the average profit over the $n$ simulated rounds, and $\sigma$ is measured from the same rounds. For 100M rounds this gives $1.96 \times 1.159 / \sqrt{10^8} = 0.023\%$, so the house edge is 0.637% ± 0.023%.

To check the shoes don't make the spread wider than $\sigma/\sqrt{n}$, I split the 100M rounds into 100 different batches of 1M. The spread of the 100 batch averages also gave ±0.023%.

I use 95% since it is the standard most people use, and it doesn't change any result here. A 99% interval only needs 2.58 standard errors instead of 1.96, while the house edge is 55 standard errors from zero and the counting edge (section 3) is over 20.

With card counting the bet changes each round, so the edge is the total profit divided by the total amount bet. The interval works the same way with each round weighted by its bet, giving +0.394% ± 0.037%.

### How many rounds
Rearranging the interval, getting within ±$h$ needs $n = (1.96\sigma/h)^2$ rounds.

| Rounds | 95% CI  |
|--------|---------|
| 100k   | ±0.72%  |
| 1M     | ±0.23%  |
| 10M    | ±0.072% |
| 100M   | ±0.023% |

At 100k rounds the margin is bigger than the house edge itself, so the simulation cannot tell if the game favours the house (that needs about 126k rounds). At 1M rounds the interval would be 0.41% to 0.86%, which agrees with the published 0.64% but would also agree with a simulator over 0.2% out. At 100M it is 0.614% to 0.660%, which rules out the simulator being more than about 0.03% off. Halving the margin again would take 400M rounds (about an hour on my laptop), and the results are already precise enough to match published figures, so this is where I stopped.

## 2. Validating the results

## 3. Card counting

## 4. Variance and risk of ruin

## 5. Kelly criterion

## 6. Limitations and next steps

## 7. Reproducing the results
