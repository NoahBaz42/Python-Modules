#!/usr/bin/env python3
import sys
import typing


def ft_file_reader() -> str | None:
    print(f"Accessing file '{sys.argv[1]}'")
    doc: None | typing.IO = None
    try:
        doc = open(sys.argv[1], "r")
        text: str = doc.read()
        print(f"---\n\n{text}\n---")
        return text
    except (OSError, UnicodeError) as e:
        print(f"Error opening file '{sys.argv[1]}': {e}\n")
        return None
    finally:
        if doc is not None:
            doc.close()
            print(f"File '{sys.argv[1]}' closed.")


def ft_file_writer(content: str) -> None:

    print("\nTransform data:")

    buff: str = ""
    for line in content.splitlines():
        buff += line + "#" + "\n"

    print("---\n")
    print(buff)
    print("---")

    new_file: typing.IO | None = None
    print("Enter a new file name (or empty): ", end="", flush=False)
    # what is a buffer?
    # what is buffer flushing?
    # how does print's buffer work?
    # why flush before readline?
    try:
        new_name: str = sys.stdin.readline()
        if new_name:
            new_file = open(new_name, "w")
            print(f"Saving data to '{new_name}'")
            new_file.write(buff)
            new_file.close()
            print(f"Data saved in file '{new_name}'.")
        else:
            print("Not saving data.")
    except (KeyboardInterrupt, EOFError):
        print("\nNot saving data.")
    except OSError as e:
        print(f"[STDERR] Error saving file '{new_name}': {e}", file=sys.stderr)
        print("Not saving data.")
    except Exception as e:
        print(f"[STDERR] Caught unexpected error: {e}", file=sys.stderr)
    finally:
        if new_file is not None and not new_file.closed:
            new_file.close()


if __name__ == "__main__":
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery & Preservation ===")
        text = ft_file_reader()
        if text is not None:
            ft_file_writer(text)
    else:
        print("Usage: ft_stream_management.py <file>\n")
