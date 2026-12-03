#!/usr/bin/env python3
import random


names: list[str] = [
    "Alice",
    "bob",
    "Charlie",
    "dylan",
    "Emma",
    "Gregory",
    "john",
    "kevin",
    "Liam"
]


new_cap: list[str] = [name.capitalize() for name in names]
cap_names: list[str] = [name for name in names if name.capitalize() == name]
scores: dict[str, int] = {name: random.randint(500, 2000) for name in new_cap}
average: float = round(sum(scores.values()) / len(scores), 2)
high_scores: dict[str, int] = {name: score
                               for (name, score) in scores.items()
                               if score > average}


def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===\n")

    print(f"Initial list of players: {names}")
    print(f"New list with all names capitalized: {new_cap}")
    print(f"New list of capitalized names only: {cap_names}")
    print()

    print(f"Score dict: {scores}")
    print(f"Score average is: {average}")
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    ft_data_alchemist()
