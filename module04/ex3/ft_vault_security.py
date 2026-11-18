
def secure_archive(file: str, content: str, action: str = "r") -> tuple[bool, str]:
	try:
		with open(file) as file:
			if action == "r":
				return (True, file.read())
			if action == "w":
				file.write(content)
				return(True, "'Content successfully written to file'")
	except Exception as error:
		return (False, str(error))

if __name__ == "__main__":
	print(f"=== Cyber Archives Security ===")
	print()
	print(f"Using 'secure_archive' to read from a nonexistent file:")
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

	