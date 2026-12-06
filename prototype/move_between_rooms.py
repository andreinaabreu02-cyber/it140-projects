"""Module Six Milestone starter for the simplified movement prototype."""
# Module Name: move_between_rooms.py
# Date of Creation: December 6, 2026
# Creator: Andreina Falcon
# Modification History: Updated command processing and input validation.
# Summary: Allows the player to move between rooms or exit the game.
# Functions: No user-defined functions.
# Variables Accessed: rooms, current_room, command, direction

# Dictionary linking each room to its available destinations.
# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    rooms = {
    "Gym Lobby": {
        "north": "Bench Press Room",
        "south": "Hall of Strength",
        "east": "Nutrition Station",
        "west": "Deadlift Dungeon"
    },
    "Squat Chamber": {
        "east": "Bench Press Room"
    },
    "Bench Press Room": {
        "south": "Gym Lobby",
        "east": "Cardio Chamber",
        "west": "Squat Chamber"
    },
    "Cardio Chamber": {
        "south": "Nutrition Station",
        "west": "Bench Press Room"
    },
    "Nutrition Station": {
        "north": "Cardio Chamber",
        "west": "Gym Lobby"
    },
    "Deadlift Dungeon": {
        "east": "Gym Lobby"
    },
    "Hall of Strength": {
        "north": "Gym Lobby",
        "east": "Tyrant's Chamber"
    },
    "Tyrant's Chamber": {
        "west": "Hall of Strength"
    }
}

# Display game instructions.
print("Welcome to Escape the Iron Dungeon!")
print("Move commands: go north, go south, go east, go west")
print("Enter exit to end the game.")
print("Capitalization does not matter.")

# Initialize the player's starting location.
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
