#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature(tests: list[str]) -> None:
    for test in tests:
        try:
            print(f"Input data is '{test}'")
            print(f"Temperature is now {input_temperature(test)}°C\n")
        except (ValueError, Exception) as error:
            print(f"Caught input_temperature error: {error}\n")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    tests: list[str] = ["25", "abc"]
    test_temperature(tests)
    print("All tests completed - program didn't crash!")
