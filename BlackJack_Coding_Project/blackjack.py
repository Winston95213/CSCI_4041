"""Automatic Blackjack for a Hit/Stand dynamic programming project.

Game reference: Al Sweigart, The Big Book of Small Python Projects,
Project 4, Blackjack. https://inventwithpython.com/bigbookpython/project4.html
New simulator with replacement, unit rewards, and dealer standing on soft 17.
All 21s count equally. No betting, doubling, splitting, or insurance.
"""
from random import Random
import argparse

# Ace is 1. Ten, Jack, Queen and King each contribute a 10.
CARDS = tuple(range(1, 11)) + (10, 10, 10)


def draw(total, soft, card):
    """Return the updated score and whether an Ace still counts as 11."""
    total += card
    if card == 1 and total <= 11:
        return total + 10, True
    if total > 21 and soft:
        return total - 10, False
    return total, soft


def reward(player, dealer):
    if player > 21:
        return -1
    if dealer > 21 or player > dealer:
        return 1
    return 0 if player == dealer else -1


dealer_memo = {}
hit_memo = {}
player_memo = {}


def dealer_ev(player, dealer, soft):
    if dealer >= 17:
        return reward(player, dealer)
    state = (player, dealer, soft)
    if state not in dealer_memo:
        dealer_memo[state] = sum(
            dealer_ev(player, *draw(dealer, soft, c)) for c in CARDS
        ) / len(CARDS)
    return dealer_memo[state]


def stand_ev(player, upcard):
    # The first recursive draw accounts for the unknown hole card.
    return dealer_ev(player, *draw(0, False, upcard))


def hit_ev(player, upcard, soft):
    state = (player, upcard, soft)
    if state not in hit_memo:
        # TODO: For each c in CARDS, call draw(player, soft, c).
        # Average optimal(new_total, upcard, new_soft) over all 13 outcomes.
        raise NotImplementedError
        # Replace the raise above with hit_memo[state] = your result.
    return hit_memo[state]


def optimal(player, upcard, soft):
    state = (player, upcard, soft)
    if state not in player_memo:
        # TODO: Return -1 for bust, stand_ev for 21, otherwise the larger EV.
        raise NotImplementedError
        # Replace the raise above with player_memo[state] = your result.
    return player_memo[state]


def decision(player, upcard, soft):
    # TODO: Replace this baseline with a comparison of hit_ev and stand_ev.
    return "Hit" if player < 17 else "Stand"


def play(rng, policy, verbose=False):
    upcard, hidden, first, second = rng.choices(CARDS, k=4)
    player, soft = draw(*draw(0, False, first), second)
    if verbose:
        print("Dealer shows", upcard, "| Player cards", first, second)
    while player < 21:
        action = policy(player, upcard, soft)
        if verbose:
            print(player, "soft" if soft else "hard", "->", action)
        if action == "Stand":
            break
        if action != "Hit":
            raise ValueError("Expected Hit or Stand")
        card = rng.choice(CARDS)
        player, soft = draw(player, soft, card)
        if verbose:
            print("Player draws", card)

    dealer, soft = draw(*draw(0, False, upcard), hidden)
    while player <= 21 and dealer < 17:
        dealer, soft = draw(dealer, soft, rng.choice(CARDS))
    result = reward(player, dealer)
    if verbose:
        print("Player", player, "| Dealer", dealer, "|", {1:"Win", 0:"Tie", -1:"Loss"}[result])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("rounds", type=int, nargs="?", default=1)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    if args.rounds < 1:
        parser.error("Choose at least one round")
    rng = Random(args.seed)
    counts = {-1: 0, 0: 0, 1: 0}
    for _ in range(args.rounds):
        counts[play(rng, decision, args.rounds == 1)] += 1
    print("Wins", counts[1], "| Losses", counts[-1], "| Ties", counts[0])
