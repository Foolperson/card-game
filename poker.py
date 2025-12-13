from asyncio.windows_events import NULL
from random import choice
from itertools import combinations

RANK_VALUES = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "Jack": 11, "Queen": 12, "King": 13, "Ace": 14
}


class Card:

    def __init__(self, number, suit):
        self.number = number
        self.suit = suit

    def __str__(self):
        return f"{self.number} of {self.suit}."

class Deck:

    def __init__(self):
        suits = ["Hearts", "Diamonds", "Spades", "Clubs"]
        numbers = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10",
                   "Jack", "Queen", "King"]
        self.cards = [Card(n, s) for s in suits for n in numbers]
    
    def __str__(self):
        if len(self.cards) == 52:  
            return "A full deck of cards."
        elif len(self.cards) <= 50:
            return f"A deck of cards with {52-len(self.cards)} cards missing."
        return "A deck of cards with 1 card missing."
     
    def draw(self):
        drawed = choice(self.cards)
        self.cards.remove(drawed)
        return drawed

class Player:
    def __init__(self, name, money=1000):
        self.name = name
        self.game = None
        self.hand = []
        self.money = money
        self.status = "Playing"
        self.combo = ""
        self.bet = 0
        self.wins = 0
        self.losses = 0

    def wager(self, amount):
        # couldn't name it bet because I need the attribute
        self.money = self.money - amount
        self.bet = amount

    def clear_hand(self):
        self.hand = []

    def get_hand(self):
        self.hand.append(self.game.deck.draw())
        self.hand.append(self.game.deck.draw())

    def add_winnings(self, winnings):
        self.money = self.money + winnings

    def fold(self):
        self.status = "Folded"

    def check(self):
        pass

    def call(self):
        self.money -= (self.game.highest_bet - self.bet)
        self.game.pot += (self.game.highest_bet - self.bet)
        self.bet = self.game.highest_bet

    def raise_bet(self, amount):
        raised_bet = self.game.highest_bet + amount
        self.money = self.money - (raised_bet - self.bet)
        self.game.pot += (raised_bet - self.bet)
        self.bet = raised_bet
        self.game.highest_bet = self.bet

    def is_active(self):
        if self.status == "Playing":
            return True
        if self.status == "Folded":
            return False
    
    def __str__(self):
        return f"{self.name} with {self.money}"

    def  show_hand(self, reveal=False):
        if reveal == True:
            return self.hand

class Game:
    def __init__(self, players: list[Player]=[]):
        self.players = players
        for player in self.players:
            player.game = self
        self.pot = 0
        self.deck = Deck()
        self.common_cards = []
        self.highest_bet = None
        
    def start_hand(self):
        for p in self.players:
            p.status = "Playing"

        for player in self.players:
            player.get_hand()
    
    def play_cards(self, type):
        if type == "flop":
            for i in range(3):
                self.common_cards.append(self.deck.draw())
        else:
            self.common_cards.append(self.deck.draw())
    
    def betting_complete(self, everyone_bet) -> bool:
        if everyone_bet == False:
            return False
        for p in self.players:
            if p.is_active() and p.bet != self.highest_bet:
                return False
        return True
    
    
    
    def play_round(self):
        everyone_bet = False
        while self.betting_complete(everyone_bet) == False:
            for player in self.players:
                active_players = [p for p in self.players if p.is_active()]
                if len(active_players) <= 1:
                    break
                if player.status == "Playing":
                    print(f"Common Cards: {", ".join(str(card) for card in self.common_cards)}\n Hand: {", ".join(str(card) for card in player.hand)}\n Current Highest Bet: {self.highest_bet}\n Current Money: {player.money}\n Pot: {self.pot}")
                    if player.bet != self.highest_bet:
                        choice = input("Would you like to call, raise, or fold?")
                    if player.bet == self.highest_bet:
                        choice = input("Would you like to check, raise, or fold?")
                    if choice == "call":
                        player.call()
                        print("Called.")
                    if choice == "raise":
                        amount = int(input("How much would you like to raise by?"))
                        player.raise_bet(amount)
                        print("Raised.")
                    if choice == "fold":
                        player.status = "Folded"
                        print("Folded.")
                    if choice == "check":
                        player.check()
                        print("Checked.")
                for i in range(50):
                    print(" ")
            everyone_bet = True
    
    def play_hand(self):
        self.start_hand()

        self.highest_bet = 0
        self.play_round()

        self.play_cards("flop")
        self.play_round()

        self.play_cards("turn")
        self.play_round()

        self.play_cards("river")
        self.play_round()

        winners = self.determine_winner()
        for w in winners:
            print(f"{w.name} wins the pot with ${self.pot}!")


    def evaluate_hand(self, cards):
        """Return a tuple that ranks the 7-card hand."""

        # Convert cards to numerical ranks & suits
        ranks = sorted([RANK_VALUES[c.number] for c in cards], reverse=True)
        suits = [c.suit for c in cards]

        # ---- Count ranks ----
        rank_counts = {}
        for r in ranks:
            rank_counts[r] = rank_counts.get(r, 0) + 1

        # Sort items by frequency first, then rank value
        sorted_ranks = sorted(rank_counts.items(), key=lambda x: (-x[1], -x[0]))

        # ---- Check for flush ----
        suit_counts = {}
        for s in suits:
            suit_counts[s] = suit_counts.get(s, 0) + 1

        flush_suit = None
        for s, count in suit_counts.items():
            if count >= 5:
                flush_suit = s

        flush_cards = []
        if flush_suit:
            flush_cards = sorted([RANK_VALUES[c.number]
                                for c in cards if c.suit == flush_suit], reverse=True)

        # ---- Check for straight ----
        unique_ranks = sorted(list(set(ranks)), reverse=True)

        # Ace-low straight check
        if 14 in unique_ranks:
            unique_ranks.append(1)

        straight_high = None
        for i in range(len(unique_ranks) - 4):
            if unique_ranks[i] - unique_ranks[i+4] == 4:
                straight_high = unique_ranks[i]
                break

        # ---- Straight flush ----
        straight_flush = None
        if flush_cards:
            fc = sorted(list(set(flush_cards)), reverse=True)
            if 14 in fc:
                fc.append(1)
            for i in range(len(fc) - 4):
                if fc[i] - fc[i+4] == 4:
                    straight_flush = fc[i]
                    break

        # ---- Ranking return format ----
        # Higher tuple wins lexicographically
        # (category, values...)
        # Category ranking:
        # 8 straight flush
        # 7 four of a kind
        # 6 full house
        # 5 flush
        # 4 straight
        # 3 three of a kind
        # 2 two pair
        # 1 pair
        # 0 high card

        # Straight flush
        if straight_flush:
            return (8, straight_flush)

        # Four of a kind
        if sorted_ranks[0][1] == 4:
            four = sorted_ranks[0][0]
            kicker = max([r for r in ranks if r != four])
            return (7, four, kicker)

        # Full house
        if sorted_ranks[0][1] == 3 and sorted_ranks[1][1] >= 2:
            return (6, sorted_ranks[0][0], sorted_ranks[1][0])

        # Flush
        if flush_cards:
            return (5, flush_cards[:5])

        # Straight
        if straight_high:
            return (4, straight_high)

        # Three of a kind
        if sorted_ranks[0][1] == 3:
            trips = sorted_ranks[0][0]
            kickers = [r for r in ranks if r != trips][:2]
            return (3, trips, kickers)

        # Two pair
        if sorted_ranks[0][1] == 2 and sorted_ranks[1][1] == 2:
            high_pair = sorted_ranks[0][0]
            low_pair = sorted_ranks[1][0]
            kicker = max([r for r in ranks if r != high_pair and r != low_pair])
            return (2, high_pair, low_pair, kicker)

        # One pair
        if sorted_ranks[0][1] == 2:
            pair = sorted_ranks[0][0]
            kickers = [r for r in ranks if r != pair][:3]
            return (1, pair, kickers)

        # High card
        return (0, ranks[:5])

    def determine_winner(self):
        best_score = None
        winners = []

        for p in self.players:
            if not p.is_active():
                continue

            seven_cards = p.hand + self.common_cards
            score = self.evaluate_hand(seven_cards)

            if best_score is None or score > best_score:
                best_score = score
                winners = [p]
            elif score == best_score:
                winners.append(p)

        return winners

Faris = Player("Faris")
Hamzeh = Player("Hamzeh")

game = Game([Faris, Hamzeh])
game.play_hand()


                        

                




# for the game class I can have the bets as an attribute as a list so I can look through and see which
# is the highest, and go through the players and ask them to match it. bets[0] should be for players[0]