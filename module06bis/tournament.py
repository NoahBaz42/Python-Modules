from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import (AggressiveStrategy, BattleStrategy,
                 StrategyError, NormalStrategy)


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    fighters = [(factory.create_base(), strategy)
                for factory, strategy in opponents]
    try:
        for i in range(len(fighters)):
            for j in range(i + 1, len(fighters)):
                creature1, strategy1 = fighters[i]
                creature2, strategy2 = fighters[j]
                print()
                print("* Battle *")
                print(f"{creature1.describe()}")
                print(" vs.")
                print(f"{creature2.describe()}")
                print(" now fight!")
                strategy1.act(creature1)
                strategy2.act(creature2)
    except StrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


def main() -> None:
    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Agressive) ]")
    battle(
        [
            (FlameFactory(), NormalStrategy()),
            (TransformCreatureFactory(), AggressiveStrategy())
        ]
    )
    print()
    print("Tournament 1 (error)")
    print(" [ (Shiftling+Agressive), (Flameling+Agressive) ]")
    try:
        battle(
            [
                (TransformCreatureFactory(), AggressiveStrategy()),
                (FlameFactory(), AggressiveStrategy())
            ]
        )
    except StrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    main()
