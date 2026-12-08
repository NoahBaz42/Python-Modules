#!/usr/bin/env python3
import sys
import typing


def ft_file_reader() -> None:

    print(f"Accessing file '{sys.argv[1]}'")
    doc: None | typing.IO = None
    try:
        doc = open(sys.argv[1], "r")
        text: str = doc.read()
        print(f"---\n\n{text}\n---")
    except (OSError, UnicodeError) as e:
        print(f"Error opening file '{sys.argv[1]}': {e}\n")
    finally:
        if doc:
            doc.close()
            print(f"File '{sys.argv[1]}' closed.")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery ===")
        ft_file_reader()
    else:
        print("Usage: ft_ancient_text.py <file>\n")
