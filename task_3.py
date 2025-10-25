from pathlib import Path

from colorama import Fore, Back, Style, init
init(autoreset=True)


def iterate_folder(path, branch=""):

    # Get all entries
    try:
        files = list(path.iterdir())

        # Loop over files/folders
        for index, item in enumerate(files):
            is_last_item = index == len(files) - 1

            # Determine connector for the first branch
            connector = "└───" if is_last_item else "├───"

            # Color settings
            if item.is_dir():
                color = Fore.CYAN + Style.BRIGHT
                reset = Style.RESET_ALL
            else:
                color = Fore.CYAN + Style.DIM
                reset = Style.RESET_ALL

            # Printing operated data
            print(branch + connector + color + item.name + reset)

            # Create and allign another branch
            if item.is_dir():
                next_branch_segment = "    " if is_last_item else "|   "

                # Recursively call the func if item is a folder
                iterate_folder(item, branch + next_branch_segment)

    # Catch exceptions and return corresponding error message
    except PermissionError:
        print(f"{Fore.RED} Permission denied {Style.RESET_ALL}")
        return
    except FileNotFoundError:
        print(f"{Fore.RED} Path is not found, try again {Style.RESET_ALL}")
        return
    except Exception as e:
        print(f"{Fore.RED} Error occured: {e} {Style.RESET_ALL}")
        return

# Example usage
try:
    iterate_folder(Path())

# Catch exceptions and return corresponding error message
except NameError:
    print(f"{Fore.RED} Path format is invalid, please try again {Style.RESET_ALL}")
except Exception as e:
    print(f"{Fore.RED} Unexpected error occured: {e} {Style.RESET_ALL}")
