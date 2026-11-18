import sys
import typing


def ft_stream_management() -> None:
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Acessing file '{sys.argv[1]}'")
        try:
            doc: typing.IO = open(sys.argv[1], "r")
            print("---")
            print()
            print(doc.read())
            print()
            print("---")
            print(f"File '{sys.argv[1]}' closed.")
            doc.close()
        except (FileNotFoundError,
                PermissionError,
                UnicodeDecodeError,
                IsADirectoryError
                ) as error:
            print(f"[STDERR] Error opening file", end=" ", file=sys.stderr)
            print(f"'{sys.argv[1]}': {error}", file=sys.stderr)
            exit()
        print()
        print("Transform data:")
        print("---")
        print()
        buff: str = ""
        infile: typing.IO = open(sys.argv[1], "r")
        content: str = infile.read()
        for line in content.splitlines():
            buff = buff + line + "#" + "\n"
        print(buff)	
        print()
        print("---")
        print("Enter a new file name (or empty): ", end= " ", flush=True)
        try:
            new_name: str = sys.stdin.readline()
            if new_name:
                print("Opening outfile")
                outfile: typing.IO[str] = open(new_name, "w")
                outfile.write(buff)
                outfile.close()
                print(f"Saving data to '{new_name}'")
                print(f"Data saved in file '{new_name}'.")
            else:
                print("Not saving data.")
        except (KeyboardInterrupt, EOFError, PermissionError) as error:
            if isinstance(error, EOFError) or isinstance(error, KeyboardInterrupt):
                new_file = "EOF/KeyboardInterrupt"
            print(f"[STDERR] Error opening file", end=" ", file=sys.stderr)
            print(f"'{new_file}': {error}", file=sys.stderr)
            print("Not saving data.")
            exit()
    else:
        print("Usage: ft_ancient_fragment.py <file>")


if __name__ == "__main__":
    ft_stream_management()
