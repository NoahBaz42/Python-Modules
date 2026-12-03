#!/usr/bin/env python3
import sys


def ft_command_quest() -> None:
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")

    if not len(sys.argv[1:]):
        print("No arguments provided!")
    else:
        print("Arguments received:", len(sys.argv[1:]))
        i: int = 1
        while i <= len(sys.argv[1:]):
            print(f"Argument {i}:", sys.argv[i])
            i += 1
    print(f"Total arguments: {len(sys.argv)}\n")


if __name__ == "__main__":
    ft_command_quest()
