import pydealer
from pydealer.const import POKER_RANKS


class Player():

    def __init__(self, name):

        self.name = name
        self.hand = None


def is_straight(hand_values):

    order = POKER_RANKS['values']
    h_ord_pos = [order[str(h)] for h in hand_values]
    h_ord_diff = []
    i = 1

    while i < len(h_ord_pos):
        h_ord_diff.append(h_ord_pos[i] - h_ord_pos[i-1])
        i += 1

    if h_ord_diff.count(1) == 4: 
        return True
    else: 
        return False

def is_flush(hand_suits):

    suit = hand_suits[0]
    
    if hand_suits[1] == hand_suits[2] == hand_suits[3] == hand_suits[4] == suit:
        return True
    else: 
        return False

def is_point(hand):

    rev_order_dict = {v-1: k for k, v in POKER_RANKS['values'].items() if k != "Joker"}
    values = [str(n) for n in range(2, 11)] + ["Jack", "Queen", "King", "Ace"]
    # suits = ["Hearts", "Clubs", "Spades", "Diamonds"]
    hand_values = [c.value for c in hand]
    hand_suits = [c.suit for c in hand]
    count_values = [str(hand_values.count(v)) for v in values]

    point = None

    if is_straight(hand_values) and is_flush(hand_suits):
        point = "Straight Flush"

    elif count_values.count("4") == 1:
        point = "Poker"

    elif count_values.count("2") == 1 and count_values.count("3") == 1:
        point = "Full House"

    elif is_flush(hand_suits):
        point = "Flush"

    elif is_straight(hand_values):
        point = "Straight"

    elif count_values.count("3") == 1:
        point = "Three of a Kind"

    elif count_values.count("2") == 2:
        point = "Two Pairs"

    elif count_values.count("2") == 1:
        point = "One Pair"
    
    return point


def high_card_score(hand):

    order = {k:int(v)*0.01 for k, v in POKER_RANKS['values'].items() if k != "Joker"}
    # suits_val = {'Spades':0.01, 'Clubs':0.05, 'Diamonds':0.1, 'Hearts':0.3}
    score_hc = [order[c.value] for c in hand][-1]
    # suit_val_hc = [suits_val[c.suit] for c in hand][-1]

    return score_hc
    

def set(hands):

    overall_points = []
    point_rank = {
        None : 0,
        'One Pair' : 10,
        'Two Pairs' : 20,
        'Three of a Kind' : 30,
        'Straight' : 40,
        'Flush' : 50,
        'Full House' : 60, 
        'Poker' : 70,
        'Straight Flush' : 80
    }

    for hand in hands:
        hand.sort(POKER_RANKS)
        point = is_point(hand)

        overall_points.append({'point':point, 'score':point_rank[point]+high_card_score(hand)})

        highest_point = 0
        index = 0
        for p in overall_points:
            if p['score'] > highest_point:
                highest_point = p['score']
            else: pass

    return overall_points






players = 2
deck = pydealer.Deck()

hand1 = pydealer.Stack()
hand2 = pydealer.Stack()
hand3 = pydealer.Stack()

deck.shuffle()
hand1.add(deck.deal(5))
hand2.add(deck.deal(5))
hand3.add(deck.deal(5))


# print(f"mano giocatore 1:\n{hand1}\n")
# print(f"mano giocatore 2:\n{hand2}\n")

points = set(hands=[hand1, hand2, hand3])

print(points)

# order = {k:int(v)*0.01 for k, v in POKER_RANKS['values'].items() if k != "Joker"}
# max_card = [order[c.value] for c in hand][-1]











