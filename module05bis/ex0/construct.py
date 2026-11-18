import os
import sys
import site
import importlib

def in_matrix() -> bool:
    if sys.prefix != sys.base_prefix:
        return True
    else:
        return False


def in_or_out() -> str:
    if sys.prefix != sys.base_prefix:
        return(os.path.basename(sys.prefix))
    else:
        return("None detected")


def construct() -> None:
    print()
    print("LABORATORY STATUS:", end= " ")
    if in_matrix():
        print("The laboratory is sealed")
    else:
        print("You are working in the open")
    print()
    path = os.getcwd()
    print(f"Current Python: {sys.executable}")
    print("Virtual Environment:", in_or_out())
    if in_matrix():
        print(f"Environment path: {sys.prefix}")
    print()
    if in_matrix():
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.")
        print()
        print("Reagent installation path:")
        print(site.getsitepackages()[0])
    else:
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print()
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows")
        print()
        print("Then run this program again.")

if __name__ == "__main__":
    construct()