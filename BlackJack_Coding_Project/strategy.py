# Possible card values
CARDS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

# Memoization tables
dealer_memo = {}
player_memo = {}
hit_memo = {}


# Calculate the new score after drawing a card
def draw(total, soft, card):
    total += card

    if card == 1 and total <= 11:
        return total + 10, True

    if total > 21 and soft:
        return total - 10, False

    return total, soft


# Calculate the reward of the game
def game_result(player, dealer):
    if player > 21:
        return -1
    elif dealer > 21:
        return 1
    elif player > dealer:
        return 1
    elif player < dealer:
        return -1
    else:
        return 0


# Basic strategy for comparison
def baseline(player, upcard, soft):
    if player < 17:
        return "Hit"
    else:
        return "Stand"