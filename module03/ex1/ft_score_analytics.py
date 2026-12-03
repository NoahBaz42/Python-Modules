#!/usr/bin/env python3
import sys


def ft_score_analytics() -> None:

    print("=== Player Score Analytics ===")
    scores: list[int] = []
    for args in sys.argv[1::]:
        try:
            if int(args) < 0:
                raise ValueError()
            scores += [(int(args))]
        except ValueError:
            print(f"Invalid parameter: '{args}'")
    if not len(scores):
        print("No scores provided. Usage: python3"
              " ft_score_analytics.py <score1> <score2> ...\n")
        return

    print("Scores processed:", scores)
    print("Total players:", len(scores))
    print("Total score:", sum(scores))
    print(f"Average score: {round(sum(scores) / len(scores), 1)}")
    print("High score:", max(scores))
    print("Low score:", min(scores))
    print("Score range:", max(scores) - min(scores))
    print()


if __name__ == "__main__":
    ft_score_analytics()
