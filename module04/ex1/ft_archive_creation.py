import sys
import typing


def ft_archive_creation() -> None:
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
            print(f"Error opening file '{sys.argv[1]}': {error}")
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
        new_name: str = input("Enter new file name (or empty): ")
        if new_name:
            try:
                new_file: typing.IO = open(new_name, "w")
                new_file.write(buff)
                print(f"Saving data to '{new_name}'")
                print(f"Data saved in file '{new_name}'.")
            except Exception as e:
                print(f"Error opening file '{new_name}': {e}")
                print("Not saving data.")
                exit()
            finally:
                new_file.close()
        else:
            print("Not saving data.")
    else:
        print("Usage: ft_ancient_fragment.py <file>")


if __name__ == "__main__":
    ft_archive_creation()
