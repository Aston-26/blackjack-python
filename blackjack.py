import random


class Card:
    card_value = {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "Jack": 10, "Queen": 10, "King": 10, "Ace": 11} # An ace is given value 11 but it can also be 1, this is handled later in the code

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def get_card_value(self):
        return Card.card_value[self.rank]


class Shoe:
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
    suits = ["Spades", "Hearts", "Diamonds", "Clubs"]

    def __init__(self, deckcount, penetration):
        self.deckcount = int(deckcount)
        self.penetration = penetration
        self.cut_card_threshold = round(self.deckcount * 52 * (1 - self.penetration))
        self.cards = []
        self.running_count = 0
        self.reset_shoe()

    def fill_shoe(self):
        for _ in range(self.deckcount):
            for suit in Shoe.suits:
                for rank in Shoe.ranks:
                    self.cards.append(Card(rank, suit))

    def shuffle_shoe(self):
        random.shuffle(self.cards)

    def reset_shoe(self):
        self.cards = [] # ensure when this function is called multiple times it clears all previous cards leftover
        self.fill_shoe()
        self.shuffle_shoe()
        self.running_count = 0

    def draw_card(self):
        card = self.cards.pop()
        self.update_count(card)
        return card

    def update_count(self, card):
        value = card.get_card_value()

        # card values are based on the Hi-Lo counting system
        # if I add different systems like Zen count in the future this will need changing
        if value <= 6:
            self.running_count += 1
        elif value >= 10:
            self.running_count -= 1

    def true_count(self):
        decks_remaining = len(self.cards) / 52
        return self.running_count / decks_remaining

    def check_reshuffle(self):
        if len(self.cards) <= self.cut_card_threshold:
            return True
        else:
            return False


class Hand:
    def __init__(self):
        self.cards = []
        self.is_soft = False
        self.is_bust = False
        self.is_doubled = False
        self.is_surrendered = False
        self.is_split = False
        self.allow_split = True # this may seem similar to the last attribute but both are necessary
        self.is_split_aces = False # split aces only receive one more card each (standard casino rule)
        self.bet = 0
        # maybe investigate how much allowing split aces reduces house edge

    def add_card(self, card):
        self.cards.append(card)

    def calculate_score(self):
        score = 0
        usable_aces = 0

        for card in self.cards:
            if card.rank == "Ace":
                score += 11
                usable_aces += 1
            else:
                score += card.get_card_value()

        while score > 21 and usable_aces > 0:
            score -= 10
            usable_aces -= 1

        if usable_aces >= 1:
            self.is_soft = True
        else:
            self.is_soft = False

        return score

    def show_hand(self):
        for card in self.cards:
            print(card.rank, "of", card.suit)

    def reset_hand(self):
        self.cards = []
        self.is_soft = False
        self.is_bust = False
        self.is_doubled = False
        self.is_surrendered = False
        self.is_split = False
        self.allow_split = True
        self.is_split_aces = False
        self.bet = 0

    def is_pair(self):
        if len(self.cards) == 2 and self.cards[0].rank == self.cards[1].rank:
            return True
        else:
            return False

    def is_blackjack(self):
        # a blackjack is 21 with the first two cards, a split hand that reaches 21 with two cards is just 21 and not a blackjack
        if len(self.cards) == 2 and self.calculate_score() == 21 and not self.is_split:
            return True
        else:
            return False



class Player:
    def __init__(self, strategy=None, betting_strategy=None, balance=1000):
        self.hands = [Hand()]
        self.strategy = strategy
        self.betting_strategy = betting_strategy
        self.balance = balance
        self.last_bet = 0
        self.last_round_payout = 0
        self.true_count = 0 # the player holds the true count to pass it to strategies later, even though logically the Shoe holds the true count

    def player_action(self, dealer_upcard, current_hand=None):
        if current_hand == None: # if no current_hand is passed in we assume the player has not split so we use their first (and only) hand
            current_hand = self.hands[0]

        if self.strategy is None:
            action = input("Enter player move (hit/stand/double/split/surrender): ").strip().lower()
            return action
        else:
            return self.strategy(current_hand, dealer_upcard)

    def get_bet(self):
        if self.betting_strategy is None:
            bet = int(input(f"Balance: {self.balance}. Enter bet amount: "))
            return bet
        else:
            return self.betting_strategy(self)


class Dealer:
    def __init__(self, hit_on_S17):
        self.hand = Hand()
        self.show_all = False # Boolean to determine if a card should still be kept face down when displaying the dealers hand
        self.hit_on_S17 = hit_on_S17 # True means the dealer hits on a soft 17, False means they stand

    def dealer_action(self):
        score = self.hand.calculate_score()
        if score <= 16:
            action = "hit"
        elif score == 17:
            if self.hand.is_soft and self.hit_on_S17:
                action = "hit"
            else:
                action = "stand"
        else:
            action = "stand"

        return action


class Rules:
    # stores all the rules for a game in one place so adding a new rule only needs a change here and wherever the rule is used
    def __init__(self, decks_in_shoe=6, penetration=0.75, max_hands=4, hit_on_S17=True, hit_split_aces=False, blackjack_payout=1.5, min_bet=0, max_bet=100):
        self.decks_in_shoe = decks_in_shoe
        self.penetration = penetration # real number on the interval [0, 1] to represent the fraction of the shoe to play before reshuffling
        self.max_hands = max_hands # maximum number of hands a player can have, i.e. 2 hands means 1 split is allowed per round
        self.hit_on_S17 = hit_on_S17 # True means the dealer hits on a soft 17, False means they stand
        self.hit_split_aces = hit_split_aces # True lets split aces be played like any other hand, standard casino rules only allow one more card each
        self.blackjack_payout = blackjack_payout
        self.min_bet = min_bet
        self.max_bet = max_bet


class Game:
    def __init__(self, rules, player=None, is_simulation=False):
        if player is None:
            self.player = Player()
        else:
            self.player = player

        self.rules = rules
        self.dealer = Dealer(rules.hit_on_S17)
        self.shoe = Shoe(rules.decks_in_shoe, rules.penetration)
        self.is_simulation = is_simulation # boolean where true represents this game is a simulation so do not display cards

    def setup_game(self): # deals initial cards and resets from previous rounds
        self.dealer.show_all = False
        self.player.hands = [Hand()]

        if self.shoe.check_reshuffle():
            self.shoe.reset_shoe()

        self.player.true_count = self.shoe.true_count()
        self.place_bet()
        self.dealer.hand.reset_hand()

        for _ in range(2):
            self.player.hands[0].add_card(self.shoe.draw_card())
            self.dealer.hand.add_card(self.shoe.draw_card())

    def player_can_bet(self):
        if self.player.balance > 0 and self.player.balance >= self.rules.min_bet:
            return True
        else:
            return False

    def bet_is_valid(self, bet):
        if bet <= 0 or bet < self.rules.min_bet or bet > self.player.balance:
            return False
        elif self.rules.max_bet is not None and bet > self.rules.max_bet:
            return False
        else:
            return True

    def place_bet(self):
        bet = self.player.get_bet()

        if self.is_simulation:
            if bet < self.rules.min_bet:
                bet = self.rules.min_bet
            if self.rules.max_bet is not None and bet > self.rules.max_bet:
                bet = self.rules.max_bet
            if bet > self.player.balance:
                bet = self.player.balance
        else:
            while not self.bet_is_valid(bet):
                if self.rules.max_bet is not None:
                    print(f"Your bet must be between {max(self.rules.min_bet, 1)} and {self.rules.max_bet}, and no more than your balance")
                elif self.rules.min_bet > 0:
                    print(f"Your bet must be at least {self.rules.min_bet} and no more than your balance")
                else:
                    print("Your bet must be more than 0 and no more than your balance")
                bet = self.player.get_bet()

        self.player.hands[0].bet = bet
        self.player.balance -= bet
        self.player.last_bet = bet

    def display_cards(self, current_hand_index=None):
        print(f"Balance: {self.player.balance}")
        print("----- Players hand(s) -----")
        for i in range(len(self.player.hands)):
            hand = self.player.hands[i]
            
            if len(self.player.hands) > 1:
                if current_hand_index == i:
                    print(f"Hand {i + 1} <----- Current hand")
                else:
                    print("Hand", i + 1)
            
            hand.show_hand()
            score = hand.calculate_score()
            
            if hand.is_bust:
                print("Score:", score, "; Bust")
            else:
                print("Score:", score)
            print("Bet:", hand.bet)
            print() # add empty line for readability

        print("------ Dealers hand -------")
        if self.dealer.show_all == False:
            print(f"{self.dealer.hand.cards[0].rank} of {self.dealer.hand.cards[0].suit}")
            print("Face-down card")
        else:
            self.dealer.hand.show_hand()
            print("Score:", self.dealer.hand.calculate_score())
        print("-" * 27)

    def player_turn(self):
        hand_index = 0
        while hand_index < len(self.player.hands):
            current_hand = self.player.hands[hand_index]
            score = current_hand.calculate_score()
            
            while score < 21 and not current_hand.is_split_aces:
                if not self.is_simulation:
                    self.display_cards(hand_index)

                dealer_upcard = self.dealer.hand.cards[0]
                current_action = self.player.player_action(dealer_upcard, current_hand) # pass in hand number here?

                if current_action == "hit":
                    current_hand.add_card(self.shoe.draw_card())

                elif current_action == "stand":
                    break

                elif current_action == "double":
                    if len(current_hand.cards) == 2 and self.player.balance >= current_hand.bet:
                        current_hand.is_doubled = True
                        current_hand.add_card(self.shoe.draw_card())
                        self.player.balance -= current_hand.bet
                        current_hand.bet = current_hand.bet * 2
                        score = current_hand.calculate_score() # calculate score, because the break below means we will not otherwise calculate the new score of the hand
                        break # break out of loop to stop the player from hitting again after they double down
                    elif len(current_hand.cards) == 2:
                        if self.is_simulation:
                            current_hand.add_card(self.shoe.draw_card())
                        else:
                            print("You do not have enough balance to double down")
                    else:
                        if self.is_simulation:
                            # defensive coding, if a strategy in simulation returns double when it shouldn't, the move is instead defaulted to hit
                            # beware as this may cause strategies to behave in an unexpected way, so I will print an error message to make it clear if this occurs
                            print("Strategy tried to double when not allowed")
                            current_hand.add_card(self.shoe.draw_card())
                        else:
                            print("You cannot double down now.")

                elif current_action == "split":
                    if current_hand.is_pair() and len(self.player.hands) < self.rules.max_hands and self.player.balance >= current_hand.bet:
                        new_hand = Hand()
                        current_hand.is_split = True
                        new_hand.is_split = True
                        new_hand.bet = current_hand.bet
                        self.player.balance -= new_hand.bet

                        # split aces only get one more card each, so mark both hands to stop the player from taking any further action on them
                        if current_hand.cards[0].rank == "Ace" and not self.rules.hit_split_aces:
                            current_hand.is_split_aces = True
                            new_hand.is_split_aces = True

                        new_hand.add_card(current_hand.cards.pop())
                        current_hand.add_card(self.shoe.draw_card())
                        new_hand.add_card(self.shoe.draw_card())
                        self.player.hands.append(new_hand)

                    else:
                        if self.is_simulation:
                            current_hand.allow_split = False
                        else:
                            print("This hand cannot be split")

                elif current_action == "surrender":
                    if len(current_hand.cards) == 2:
                        current_hand.is_surrendered = True
                        break
                    else:
                        print("You cannot surrender now")

                else:
                    print("Invalid action")

                score = current_hand.calculate_score()

            if score > 21:
                current_hand.is_bust = True
            hand_index += 1
 
    def dealer_turn(self):
        self.dealer.show_all = True

        if self.is_simulation == False:
            self.display_cards()

        action = self.dealer.dealer_action()
        while action == "hit":
            self.dealer.hand.add_card(self.shoe.draw_card())

            if self.is_simulation == False:
                self.display_cards() # add newlines where appropriate (so not just here) so that the command line running of the program looks cleaner
            action = self.dealer.dealer_action()

    def determine_winner(self):
        results = []
        dealer_score = self.dealer.hand.calculate_score()

        for hand in self.player.hands:
            player_score = hand.calculate_score()

            if hand.is_blackjack() and self.dealer.hand.is_blackjack():
                results.append("Push")
            elif hand.is_blackjack():
                results.append("Player")
            elif self.dealer.hand.is_blackjack():
                results.append("Dealer")
            elif hand.is_bust or hand.is_surrendered:
                results.append("Dealer")
            elif dealer_score > 21:
                results.append("Player")
            elif player_score > dealer_score:
                results.append("Player")
            elif dealer_score > player_score:
                results.append("Dealer")
            else:
                results.append("Push")

        return results

    def calculate_payout(self, hand, outcome):
        if hand.is_surrendered:
            return -0.5 * hand.bet
        elif outcome == "Player":
            if hand.is_blackjack():
                return self.rules.blackjack_payout * hand.bet
            else:
                return hand.bet
        elif outcome == "Dealer":
            return -hand.bet
        else:
            return 0

    def settle_bets(self, results):
        round_payout = 0
        for i in range(len(results)):
            hand = self.player.hands[i]
            payout = self.calculate_payout(hand, results[i])
            self.player.balance += hand.bet + payout
            round_payout += payout

        self.player.last_round_payout = round_payout

    def play_round(self):
        self.setup_game()

        # check for blackjack before either the player or dealer take their turn, if either has blackjack the round ends immediately
        if self.player.hands[0].is_blackjack() or self.dealer.hand.is_blackjack():
            self.dealer.show_all = True
            if self.is_simulation == False:
                self.display_cards()
        else:
            self.player_turn()
            self.dealer_turn()

        results = self.determine_winner()
        self.settle_bets(results)
        return results

if __name__ == "__main__":
    print("Welcome!")
    print("To play blackjack here, simply enter your move as hit/stand/double/surrender/split exactly as written here (lowercase with no spaces)")
    print("You can use \"double\" to double down, and \"surrender\" to surrender, but only on your first action for a hand")
    print("-" * 27)

    myrules = Rules(6, max_bet=None) # change any of the arguments here to play with different rules, anything left out uses the default
    mygame = Game(myrules) # small test to play the game
    print(f"Shoe cut card threshold: {mygame.shoe.cut_card_threshold}")

    play_again = "yes"
    while play_again == "yes" and mygame.player_can_bet():
        results = mygame.play_round()
        print ("-" * 27)

        # enumerate should work here, maybe add that later
        for i in range(len(results)):
            hand_outcome = results[i]
            
            if hand_outcome == "Push":
                print("Hand", i + 1, ": Push; bet returned")
            else:
                print("Hand", i + 1, ":", hand_outcome, "wins")

        print("Balance:", mygame.player.balance)

        if mygame.player_can_bet():
            play_again = input("Play another round? (yes/no): ").strip().lower()
            while play_again != "yes" and play_again != "no":
                print("Please enter yes or no")
                play_again = input("Play another round? (yes/no): ").strip().lower()
        else:
            print("You do not have enough balance to bet again. Game over.")

    print("Thanks for playing! Final balance:", mygame.player.balance)
