#!/usr/bin/env python3
import sys
import typing


def ft_ancient_text() -> None:
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery ===")
        print(f"Acessing file '{sys.argv[1]}'")
        try:
            doc: typing.IO = open(sys.argv[1], "r")
            print(f"---\n{doc.read()}\n---")
            print(f"File '{sys.argv[1]}' closed.")
            doc.close()
        except (FileNotFoundError, PermissionError) as error:
            print(f"Error opening file '{sys.argv[1]}': {error}")
    else:
        print("Usage: ft_ancient_fragment.py <file>")


if __name__ == "__main__":
    ft_ancient_text()
