#!/usr/bin/env python3
def secure_archive(
    path: str,
    content: str,
    action: str = "r"
) -> tuple[bool, str]:
    try:
        with open(path, action) as file:
            if action == "r":
                return (True, file.read())
            elif action == "w":
                file.write(content)
                return (True, "'Content successfully written to file'")
            else:
                return (False, "Invalid operation!")
    except Exception as error:
        return (False, str(error))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("not/existing/file", "lerolero", "r"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("/etc/master.passwd", "lerolero", "r"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive("ohmygod.txt", "lerolero", "r"))
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("ohmygod.txt", "lerolero", "w"))
