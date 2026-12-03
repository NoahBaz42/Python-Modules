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
        'Collector Supreme',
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
    final: set = set(random.sample(achievements, value))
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
    distinct: set = set()
    for gamers in players:
        distinct = distinct.union(gamers.achievements)

    print(f"All distinct achievements: {distinct}")
    print()

    common: set[str] = set(achievements)

    for i in range(1, len(names)):
        common = set.intersection(players[i].achievements, common)

    print(f"Common achievements: {common}")
    print()

    for gamer in players:
        unique: set[str] = set(gamer.achievements)
        for i in range(1, len(players)):
            if players is gamer:
                continue
            unique = set.difference(unique, players[i].achievements)
        print(f"Only {gamer.name} has: {unique}")
    print()

    for gamers in players:
        print(f"{gamers.name} is missing: ", end=" ")
        print(f"{set(achievements).difference(gamers.achievements)}")


if __name__ == "__main__":
    ft_achievement_tracker()
