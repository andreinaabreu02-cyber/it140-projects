"""Module Six Milestone: Escape the Iron Dungeon movement prototype."""

# Module Name: move_between_rooms.py
# Date of Creation: December 6, 2026
# Creator: Andreina Falcon
# Modification History: Initial simplified movement prototype.
# Summary: Allows the player to move between rooms or exit the game.
# Functions: No user-defined functions.
# Variables Accessed: rooms, current_room, command, direction

# Dictionary linking each room to its available destinations.
rooms = {
    "Gym Lobby": {
        "north": "Bench Press Room"
    },
    "Bench Press Room": {
        "south": "Gym Lobby",
        "east": "Cardio Chamber"
    },
    "Cardio Chamber": {
        "west": "Bench Press Room"
    }
}

# Display game instructions.
print("Welcome to Escape the Iron Dungeon!")
print("Move commands: go north, go south, go east, go west")
print("Enter exit to end the game.")
print("Capitalization does not matter.")

# Set the player's starting room.
current_room = "Gym Lobby"

# Continue gameplay until the player chooses to exit.
while True:
    print("---------------------------")
    print(f"You are in the {current_room}")

    # Convert input to lowercase and separate it into words.
    command = input("Enter your move: ").lower().split()

    # Validate empty input.
    if len(command) == 0:
        print("Please enter a command.")

    # End the game when the player enters exit.
    elif command == ["exit"]:
        break

    # Validate the movement command.
    elif len(command) == 2 and command[0] == "go":
        direction = command[1]

        # Move only if the direction is available.
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You can't go that way!")

    # Handle all other invalid commands.
    else:
        print("Invalid command! Enter go followed by a direction, or exit.")

print("Thank you for playing!")
