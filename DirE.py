import os
import subprocess
import shutil
import sys

GREEN = "\033[92m"
CYAN  = "\033[96m"
RED   = "\033[91m"
RESET = "\033[0m"

SUPPORTED_TOOLS = [
    "gobuster",
    "feroxbuster",
    "ffuf",
    "dirb"
]


def print_error(prompt):
    print(f"{RED}[-] " + prompt + f"{RESET}")

def print_succes(prompt):
    print(f"{GREEN}[+] " + prompt + f"{RESET}")

def print_info(prompt):
    print(f"{CYAN}[+] " + prompt + f"{RESET}")


def print_banner():
    print(GREEN + r"""
  ____  _      _____
 |  _ \(_)_ __| ____|
 | | | | | '__|  _|
 | |_| | | |  | |___
 |____/|_|_|  |_____|
""" + RESET)

    print(CYAN + "  DirE v0.1.0")
    print("  Directory Enumeration Tool")
    print("  --------------------------" + RESET)

def select_item(items, prompt):
    for index, item in enumerate(items):
        print(f"[{index}] {item}")

    while True:
        choice = input(f"{prompt} (q to quit): ")

        if choice.strip().lower() == "q":
            print("Exiting DirE...")
            sys.exit(0)

        try:
            index = int(choice)

            if 0 <= index < len(items):
                return items[index]

            print(f"{RED}Invalid selection!{RESET}")

        except ValueError:
            print(f"{RED}Enter a valid index!{RESET}")

        print()

def detect_tools():
    tools = []

    for tool in SUPPORTED_TOOLS:
        if shutil.which(tool) is not None:
            tools.append(tool)

    return tools

def detect_wordlists(directory):
    wordlists = []

    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".txt"):
                wordlists.append(os.path.join(root, file))

    return sorted(wordlists)

def run_enumeration(tool, url, wordlist):
    print_info(f"Running {tool} with {wordlist} as a wordlist")
    match tool:
        case "gobuster":
            subprocess.run(["gobuster",
                "dir",
                "--url", f"{url}",
                "--wordlist", f"{wordlist}"
            ])
        case "feroxbuster":
            subprocess.run(["feroxbuster",
                "-u", f"{url}",
                "-w", f"{wordlist}"])
        case "ffuf":
            subprocess.run([
                "ffuf",
                "-w", f"{wordlist}",
                "-u", f"{url}"
            ])
        case "dirb":
            subprocess.run([
                "dirb",
                f"{url}",
                f"{wordlist}"
            ])



def main():
    print_banner()

    tools = detect_tools()
    if not tools:
        print_error("No supported tools found!")
        exit(0)

    print_succes(f"Found {len(tools)} tools")
    tool = select_item(tools, "Select a tool to use for enumeration: ")
    print_succes(f"Selected tool {tool}")
    print()

    url = input("Enter target url: ")
    wordlist_dir = input("Enter Wordlists dir: ")

    wordlist_dir = os.path.expanduser(wordlist_dir)

    if not os.path.isdir(wordlist_dir):
        print_error("Invalid Directory!")
        sys.exit(1)

    wordlists = detect_wordlists(wordlist_dir)

    print_succes(f"Found {len(wordlists)} wordlists")

    wordlist = select_item(wordlists, "Select a wordlists to use: ")
    print_succes(f" Selected wordlist: {wordlist}")

    run_enumeration(tool, url, wordlist)


if __name__ == "__main__":
    main()
        

