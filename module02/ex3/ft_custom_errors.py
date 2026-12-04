#!/usr/bin/env python3

class GardenError(Exception):

    def __init__(self, error: str = "Unknown garden error") -> None:
        self.error = error
        super().__init__(error)


class PlantError(GardenError):
    def __init__(self, error: str = "Unknown plant error") -> None:
        self.error = error


class WaterError(GardenError):
    def __init__(self, error: str = "Unknown water error") -> None:
        self.error = error


def tomato_exceptions(tomato: int) -> None:
    # tomato lasts 2 weeks in the fridge; more and it will start wilting
    if tomato > 14:
        raise PlantError("The tomato plant is wilting!")


def water_exceptions(tank_water: int) -> None:
    # how many liters in the tank: less then 5 is too little
    if tank_water < 5:
        raise WaterError("Not enough water in the tank!")


def ft_custom_errors() -> None:

    print("=== Custom Garden Errors Demo ===\n")
    wrong_tests: list[tuple] = [
        (tomato_exceptions, 15, "PlantError"),
        (water_exceptions, 3, "WaterError"),
    ]

    for function, value, type in wrong_tests:
        print(f"Testing {type}...")
        try:
            function(value)
        except WaterError as error:
            print(f"Caught WaterError: {error}\n")
        except PlantError as error:
            print(f"Caught PLantError: {error}\n")

    print("Testing catching all garden errors...")
    for function, value, type in wrong_tests:
        try:
            function(value)
        except GardenError as error:
            print(f"Caught GardenError: {error}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    ft_custom_errors()
