import re


TOTAL_HELP_WIDTH = 120
COMMAND_COLUMN_WIDTH = 25
FORMAT_COLUMN_WIDTH = 30


# Stores all the commands available in the bot (used in get_help() function)
COMMAND_REGISTRY = [  # command column width - 25, format column width - 30, description column width - 65, total width 120
    {
        "command": "hello",
        "format": "hello",
        "description": "Ask 'How can I help you?'"
    }, 
    {
        "command": "add [NAME] [PHONE]",
        "format": "add Anna +380633727223",
        "description": "Add new contact to your contacts list."
    },
    {
        "command": "change [NAME] [PHONE]",
        "format": "change Daniil +380637927223",
        "description": "Change a specified contact's phone number."
    },
    {
        "command": "phone [NAME]",
        "format": "phone John",
        "description": "Return a specified contact's phone number."
    },
    {
        "command": "all",
        "format": "all",
        "description": "Return all contacts as a box."
    },
    {
        "command": "help",
        "format": "help",
        "description": "Return help for commands as a box."
    }
]


# Parse an user input to receive command and other arguments
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


# Add new contact if doesn't exist yet, otherwise return corresponding error message 
def add_contact(args, contacts):
    name, phone = args
    pattern = r'^\+380\d{9}$'
    match = re.fullmatch(pattern,phone)

    # Checks if all characters in the name are in the alphabet 
    if not name.isalpha():
        return "Invalid name. Please try again using alphabet characters only."
    # Checks if phone number match the pattern 
    if not match:
        return "Invalid phone number format. Please try again starting with +380."
    # Checks if name in contacts dict
    if name in contacts:
        return f"Contact with this name '{name}' already exists."
    # Checks if phone number in contacts dict
    if phone in contacts.values():
        return f"Contact with this phone number '{phone}' already exists."
    
    # If no issues found, add new contact
    contacts[name] = phone
    return "Contact added."


# Change phone number if contact with such a name exists and phone number match international pattern, otherwise return corresponding error message
def change_number(args, contacts):
    name, phone = args
    pattern = r'^\+380\d{9}$'
    match = str(re.search(pattern,phone))

    # Checks if name is in the contacts dict 
    if name not in contacts:
        return f"Contact {name} doesn't exist. Please try again."
    # Checks if phone number match the international pattern
    if not match:
        return "Invalid phone number format. Please try again starting with +380."
    
    # If no issues found, change contact's phone number
    contacts.update({name: phone})
    return "Contact changed."


# Show phone number of a specified contact if contact with such a name exists, otherwise return corresponding error message
def show_phone(args, contacts):
    name = args
    user = "".join(name)

    # Checks if contact with such a name exists
    if user not in contacts:
        return f"Contact with name {user} doesn't exist."
    
    # If no issues found, show the phone number of the specified contact
    phone = contacts.get(user)
    return f"{user}'s phone number is {phone}."


# Show all contacts within a box, if there are no contacts show empty box
def show_all_contacts(contacts):
    TOTAL_WIDTH = 50
    users_lines = []

    # Create an upper part of the box and append it to a list 
    num_contacts = len(contacts)
    header_text = f"CONTACTS LIST ({num_contacts} Contacts)".center(TOTAL_WIDTH)
    users_lines.append("╔" + "═" * TOTAL_WIDTH + "╗")
    users_lines.append("║" + header_text + "║")
    users_lines.append("╟" + "─" * TOTAL_WIDTH + "╢")

    # Loop over contacts, create lines for them and append them to the list 
    for name, phone in contacts.items():
        user_info = f"{name}'s phone number is {phone}.".ljust(TOTAL_WIDTH - 1)
        middle_section = "║ " + user_info + "║"
        users_lines.append(middle_section)

    # Append a bottom part of the box to the list 
    users_lines.append("╚" + "═" * TOTAL_WIDTH + "╝")
    
    # Join all list's components with "\n" and return the box as a string
    return "\n".join(users_lines)


# Dynamic help box, assosiated with COMMAND REGISTRY constant 
def get_help():
    help_lines = []

    # Create an upper part of the box and append it to a list
    help_lines.append("╔" + "═" * TOTAL_HELP_WIDTH + "╗")
    header_text = f"ASSISTANT BOT'S HELP".center(TOTAL_HELP_WIDTH)
    help_lines.append("║" + header_text + "║")
    help_lines.append("╟" + "─" * TOTAL_HELP_WIDTH + "╢")
    
    utility_line = ("Command".ljust(COMMAND_COLUMN_WIDTH) +
                    "Example".ljust(FORMAT_COLUMN_WIDTH) +
                    "Description")

    help_lines.append("║" + utility_line.ljust(TOTAL_HELP_WIDTH) + "║")
    help_lines.append("╟" + "─" * TOTAL_HELP_WIDTH + "╢")

    # Loop over commands list, create lines for them and add them to the list
    for item in COMMAND_REGISTRY:
        command = item["command"].ljust(COMMAND_COLUMN_WIDTH)
        example = item["format"].ljust(FORMAT_COLUMN_WIDTH)
        description = item["description"]

        line = f"{command}{example}{description}".ljust(TOTAL_HELP_WIDTH)
        help_lines.append("║" + line + "║")
    
    # Add a bottom part of the box to the list
    help_lines.append("╚" + "═" * TOTAL_HELP_WIDTH + "╝")

    # Join all list's components with "\n" and return the box as a string
    return "\n".join(help_lines)


# Operate the whole program, store all contacts, ask for an input, match commands to execute them
def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Goodbye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_number(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all_contacts(contacts))
        elif command == "help":
            print(get_help())
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
