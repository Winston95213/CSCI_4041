"""Interactive and automatic Blackjack for a Hit/Stand dynamic programming project.

Game reference: Al Sweigart, The Big Book of Small Python Projects,
Project 4, Blackjack. https://inventwithpython.com/bigbookpython/project4.html
Manual mode uses one shuffled deck. Algorithm mode draws with replacement.
Dealer stands on soft 17. All 21s count equally. No splitting or insurance.
"""
from random import Random
import argparse

import strategy
from strategy import CARDS, draw, game_result, baseline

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
    return strategy.dp_strategy(player, upcard, soft)


RANKS = "A 2 3 4 5 6 7 8 9 10 J Q K".split()
DECK = [(value, rank + suit) for suit in "♠♥♦♣"
        for value, rank in zip(CARDS, RANKS)]


def show(cards):
    return " ".join(f"[{label}]" for value, label in cards)


def number(prompt, limit):
    while True:
        answer = input(prompt).strip().lower()
        if answer == "q":
            raise SystemExit
        if answer.isdecimal() and 1 <= int(answer) <= limit:
            return int(answer)
        print(f"Enter 1 to {limit}, or Q to quit.")


def human_move(can_double):
    choices = {"h": "Hit", "s": "Stand", "q": "Quit"}
    if can_double:
        choices["d"] = "Double"
    while True:
        key = input(" / ".join(choices.values()) + " > ").strip().lower()
        if not key:
            continue
        if key == "q" or key == "quit":
            raise SystemExit
        for letter, action in choices.items():
            if key in (letter, action.lower()):
                return action


def play(rng, policy, verbose=False, *, bet=1, balance=None):
    """Use policy=None for keyboard input. Return the net change in points."""
    manual = policy is None
    verbose = verbose or manual
    if manual:
        deck = DECK.copy()
        rng.shuffle(deck)

    def take():
        return deck.pop() if manual else rng.choice(DECK)

    house = [take(), take()]
    hand = [take(), take()]
    upcard = house[1][0]
    player, soft = draw(*draw(0, False, hand[0][0]), hand[1][0])
    while True:
        if verbose:
            print("Dealer [?]", house[1][1])
            print("Player", show(hand), player, "soft" if soft else "hard")
        if player >= 21:
            break
        can_double = manual and len(hand) == 2 and balance is not None and balance >= 2 * bet
        action = human_move(can_double) if manual else policy(player, upcard, soft)
        if verbose:
            print("Action:", action)
        if action == "Stand":
            break
        if action == "Double" and can_double:
            bet *= 2
        elif action != "Hit":
            raise ValueError("Algorithm must return Hit or Stand")
        hand.append(take())
        player, soft = draw(player, soft, hand[-1][0])
        if action == "Double":
            break

    dealer, soft = draw(*draw(0, False, upcard), house[0][0])
    while player <= 21 and dealer < 17:
        house.append(take())
        dealer, soft = draw(dealer, soft, house[-1][0])
    outcome = reward(player, dealer)
    if verbose:
        print("Player", show(hand), player)
        print("Dealer", show(house), dealer)
        print({1: "Win", 0: "Tie", -1: "Loss"}[outcome], f"{bet * outcome:+d}")
    return bet * outcome


def simulate(rng, rounds, policy):
    counts = {-1: 0, 0: 0, 1: 0}
    for _ in range(rounds):
        counts[play(rng, policy, rounds == 1)] += 1
    print("Wins", counts[1], "| Losses", counts[-1], "| Ties", counts[0])
    print("Mean reward", (counts[1] - counts[-1]) / rounds)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("rounds", type=int, nargs="?")
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    rng = Random(args.seed)
    if args.rounds is not None:
        if args.rounds < 1:
            parser.error("Choose at least one round")
        return simulate(rng, args.rounds, decision)

    balance = 5000
    while True:
        mode = number("\n1. Play yourself   2. Run algorithm   Q. Quit\n> ", 2)
        if mode == 2:
            rounds = number("Rounds (1 to 1000000) > ", 1000000)
            simulate(rng, rounds, decision)
        elif balance:
            bet = number(f"Balance {balance} points. Bet > ", balance)
            balance += play(rng, None, bet=bet, balance=balance)
            print("Balance:", balance)
        else:
            print("No points left. Restart to reset the balance.")


if __name__ == "__main__":
    main()
