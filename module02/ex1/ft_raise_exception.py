#!/usr/bin/env python3


def input_temperature(temp_str: str) -> int:
    graus = int(temp_str)
    if graus > 40:
        raise Exception(f"{graus}°C is too hot for plants (max 40°C)")
    elif graus < 0:
        raise Exception(f"{graus}°C is too cold for plants (min 0°C)")
    else:
        return graus


def test_temperature(tests: list[str]) -> None:
    for test in tests:
        try:
            print(f"Input data is '{test}'")
            print(f"Temperature is now {input_temperature(test)}°C\n")
        except (ValueError, Exception) as error:
            print(f"Caught input_temperature error: {error}\n")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===\n")
    tests = ["25", "abc", "100", "-50"]
    test_temperature(tests)
    print("All tests completed - program didn't crash!")
