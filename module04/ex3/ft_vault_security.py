#!/usr/bin/env python3
def secure_archive(
    path: str,
    content: str = "content written to file",
    action: str = "r"
) -> tuple[bool, str]:
    try:
        if action == "r":
            with open(path, action) as file:
                return (True, file.read())
        elif action == "w":
            with open(path, action) as file:
                file.write(content)
                return (True, "'Content successfully written to file'")
        else:
            return (False, "Invalid operation!")
    except Exception as error:
        return (False, str(error))


# def test_secure_archive() -> tuple[bool, str]:
#     has_content: bool
#     has_flag: bool

#     path = input("Path to file: ")
#     data = input("Content (optional): ")
#     flag = input("Action (optional): ")

#     has_content = False if data == '' else True
#     has_flag = False if flag == '' else True

#     return secure_archive(path) if not has_content and not has_flag \
#         else secure_archive(path, content=data) if not has_flag \
#         else secure_archive(path, action=flag) if not has_content \
#         else secure_archive(path, content=data, action=flag)


# if __name__ == "__main__":
    # print(test_secure_archive())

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
    print(secure_archive("ohmygod.txt", "w"))
