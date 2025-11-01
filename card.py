from random import choice

class Card:

    def __init__(self, number, suit):
        self.number = number
        self.suit = suit

    def __str__(self):
        return f"{self.number} of {self.suit}."
    
a = Card("Ace", "Hearts")
b = Card("2", "Hearts")
c = Card("3", "Hearts")
d = Card("4", "Hearts")
e = Card("5", "Hearts")
f = Card("6", "Hearts")
g = Card("7", "Hearts")
h = Card("8", "Hearts")
i = Card("9", "Hearts")
j = Card("10", "Hearts")
k = Card("Jack", "Hearts")
l = Card("Queen", "Hearts")
m = Card("King", "Hearts")

n = Card("Ace", "Diamonds")
o = Card("2", "Diamonds")
p = Card("3", "Diamonds")
q = Card("4", "Diamonds")
r = Card("5", "Diamonds")
s = Card("6", "Diamonds")
t = Card("7", "Diamonds")
u = Card("8", "Diamonds")
v = Card("9", "Diamonds")
w = Card("10", "Diamonds")
x = Card("Jack", "Diamonds")
y = Card("Queen", "Diamonds")
z = Card("King", "Diamonds")

A = Card("Ace", "Spades")
B = Card("2", "Spades")
C = Card("3", "Spades")
D = Card("4", "Spades")
E = Card("5", "Spades")
F = Card("6", "Spades")
G = Card("7", "Spades")
H = Card("8", "Spades")
I = Card("9", "Spades")
J = Card("10", "Spades")
K = Card("Jack", "Spades")
L = Card("Queen", "Spades")
M = Card("King", "Spades")

N = Card("Ace", "Clubs")
O = Card("2", "Clubs")
P = Card("3", "Clubs")
Q = Card("4", "Clubs")
R = Card("5", "Clubs")
S = Card("6", "Clubs")
T = Card("7", "Clubs")
U = Card("8", "Clubs")
V = Card("9", "Clubs")
W = Card("10", "Clubs")
X = Card("Jack", "Clubs")
Y = Card("Queen", "Clubs")
Z = Card("King", "Clubs")


class Deck:

    def __init__(self):
        self.cards = [a, b, c, d, e, f, g, h, i, j, k, l, m, 
            n, o, p, q, r, s, t, u, v, w, x, y, z,
            A, B, C, D, E, F, G, H, I, J, K, L, M,
            N, O, P, Q, R, S, T, U, V, W, X, Y, Z]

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
    def __init__()