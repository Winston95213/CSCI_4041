from blackjack import play, decision
from random import Random


def main():
    rng = Random()
    play(rng, decision, True)


if __name__ == "__main__":
    main()