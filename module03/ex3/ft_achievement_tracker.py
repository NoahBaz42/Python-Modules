#!/usr/bin/env python3
import random

achievements: list[str] = [
        'Crafting Genius',
        'World Savior',
        'Master Explorer',
        'Collector Supreme',
        'Untouchable',
        'Boss Slayer',
        'Strategist',
        'Unstoppable',
        'Sharp Mind',
        'Speed Runner',
        'Survivor',
        'Treasure Hunter',
        'First Steps'
    ]


class Gamers():
    def __init__(self, name: str, achievements: set[str]) -> None:
        self.name = name
        self.achievements = achievements


def gen_player_achievements() -> set[str]:
    value: int = random.randint(1, len(achievements))
    final: set[str] = set(random.sample(achievements, value))
    return final


def ft_achievement_tracker() -> None:
    print("=== Achievement Tracker System ===\n")

    players: list[Gamers] = []
    names: list[str] = ['Alice', 'Bob', 'Charlie', 'Dylan']
    for user in names:
        players.append(Gamers(user, gen_player_achievements()))

    for gamer in players:
        print(f"Player {gamer.name}: {gamer.achievements}")

    print()
    distinct: set[str] = set()
    for gamers in players:
        distinct = distinct.union(gamers.achievements)

    print(f"All distinct achievements: {distinct}")
    print()

    common: set[str] = set.intersection(*[g.achievements for g in players])

    print(f"Common achievements: {common}")
    print()

    for gamer in players:
        others = [p for p in players if p is not gamer]
        unique: set[str] = set(gamer.achievements)
        for other in others:
            unique = unique.difference(other.achievements)
        print(f"Only {gamer.name} has: {unique}")
    print()

    for gamers in players:
        print(f"{gamers.name} is missing: ", end="")
        print(f"{set(achievements).difference(gamers.achievements)}")


if __name__ == "__main__":
    ft_achievement_tracker()
