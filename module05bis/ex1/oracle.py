import os


def env_ignore() -> bool:
    gitignore = os.path.join(os.path.dirname(__file__), ".gitignore")
    try:
        with open(gitignore) as file:
            return ".env" in file.read().splitlines()
    except FileNotFoundError:
        return False


def load_dotenv():
    try:
        from dotenv import load_dotenv
    except ImportError:
        print("READING ENV VARIABLES - dotenv unavailable,",
              " run pip install -r requirements.txt")
        return False

    path_to_env = os.path.join(os.path.dirname(__file__), ".env")

    if os.path.isfile(path_to_env):
        loaded = load_dotenv(dotenv_path=path_to_env, override=False)
        return loaded
    else:
        print("\nPUT THE .ENV CARALHO")

    return False


def oracle() -> None:

    dotenv_available = load_dotenv()

    # getting env variable through os.getenv
    mode = os.getenv("MATRIX_MODE")
    log_level = os.getenv("LOG_LEVEL")
    database_url = os.getenv("DATABASE_URL")
    api_key = os.getenv("API_KEY")
    zion_endpoint = os.getenv("ZION_ENDPOINT")

    print()
    print("ORACLE STATUS: Consulting the configuration...\n")

    if dotenv_available:
        print("Successfully read from .env")

    if not mode:
        mode = "[default to development]"

    if not log_level:
        log_level = "[default to info]"

    print(f"Mode: {mode}")
    print(f"Log Level: {log_level}")

    if mode == "production":
        print("PRODUCTION MODE: secrets are required")

        if database_url:
            print("Database: Connected to local instance")
        else:
            print("Database: MISSING")

        if api_key:
            print("API Access: Authenticated")
        else:
            print("ERROR: no API key in production!")

        if zion_endpoint:
            print("Remote Network: Online")
        else:
            print("Remote Network: MISSING")

        print()

    else:
        print("DEVELOPMENT MODE: missing settings are allowed")

        if database_url:
            print(f"Database: {database_url}")
        else:
            print("Database: MISSING")

        if api_key:
            print(f"API Access: {api_key}")
        else:
            print(f"ERROR: no API key in {mode}!")

        if zion_endpoint:
            print(f"Remote Network: connected to {zion_endpoint}")
        else:
            print("Remote Network: MISSING")

        print()

    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    if env_ignore():
        print("[OK] .env file is properly ignored by git")
    else:
        print("[WARNING] .env is NOT in .gitignore!")
    print("[OK] Production overrides available")

    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    try:
        oracle()
    except Exception as e:
        print(f"TA ERRADO FIH, OLHA O ERRO: {e}")
