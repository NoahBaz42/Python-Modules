import sys
import typing


def ft_archive_creation() -> None:
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Acessing file '{sys.argv[1]}'")
        try:
            with open(sys.argv[1], "r") as doc:
                print("---")
                print()
                print(doc.read())
                print()
                print("---")
                print(f"File '{sys.argv[1]}' closed.")
        except (FileNotFoundError,
                PermissionError,
                UnicodeDecodeError,
                IsADirectoryError
                ) as error:
            print(f"Error opening file '{sys.argv[1]}': {error}")
            exit()
        print()
        print("Transform data:")
        print("---")
        print()
        buff: str = ""
        with open(sys.argv[1], "r") as infile:
            content: str = infile.read()
            for line in content.splitlines():
                buff = buff + line + "#" + "\n"
            print(buff)
        print()
        print("---")
        try:
            new_file: str = input("Enter a new file name (or empty): ")
            if new_file:
                outfile: typing.IO[str]
                print("Opening outfile")
                with open(new_file, "w") as outfile:
                    outfile.write(buff)
                    print(f"Saving data to '{new_file}'")
                    print(f"Data saved in file '{new_file}'.")
            else:
                print("Not saving data.")
        except (KeyboardInterrupt, EOFError, PermissionError) as error:
            if isinstance(error, EOFError) or isinstance(error, KeyboardInterrupt):
                new_file = "EOF/KeyboardInterrupt"
            print(f"\nError opening file: '{new_file}': {error}")
            print("Not saving data.")
            exit()
    else:
        print("Usage: ft_ancient_fragment.py <file>")


if __name__ == "__main__":
    ft_archive_creation()
