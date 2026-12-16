# Possible card values
CARDS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

# Memoization tables
dealer_memo = {}
player_memo = {}
hit_memo = {}


# Calculate the new score if either player or the dealer got a A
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


# Calculate the expected value based on the dealer's possible cards
def dealer_ev(player, dealer, soft):
    state = (player, dealer, soft)

    # Check if the state has already been calculated
    if state in dealer_memo:
        return dealer_memo[state]

    # Dealer stops drawing when reaching 17 or higher
    if dealer >= 17:
        return game_result(player, dealer)

    total = 0

    # Go through every possible card the dealer can draw
    for card in CARDS:
        new_dealer, new_soft = draw(dealer, soft, card)

        # Recursively calculate the expected value
        total += dealer_ev(player, new_dealer, new_soft)

    # Calculate the average and store it in the dictionary
    dealer_memo[state] = total / len(CARDS)

    return dealer_memo[state]


# Calculate the expected value if the player stands
def stand_ev(player, upcard):
    dealer, soft = draw(0, False, upcard)  # Initialize the dealer's hand

    return dealer_ev(player, dealer, soft)

