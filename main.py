# IS Final Project

import csv

players = []

FILE_NAME = "data/volleyball_stats.csv"

# Function will add player and their number to roster
def add_player():
    name = input("Enter player name: ")
    number = int(input("Enter jersey number: "))

    player = {
        "name": name,
        "number": number,
        "kills": 0,
        "errors": 0,
        "attempts": 0,
        "aces": 0,
        "digs": 0
}

    players.append(player)
    print("Player added successfully")

# Function will find player
def find_player(number):
    for player in players:
        if player["number"] == number:
            return player
    return None

# Function will ask for stats entry
def enter_stats():
    number = int(input("Enter jersey number: "))
    player = find_player(number)
    if player is None:
        print("Player not found.")
        return

    print("Entering statistics for", player["name"])

    player["kills"] = int(input("Enter kills: "))
    player["errors"] = int(input("Enter attack errors: "))
    player["attempts"] = int(input("Enter attack attempts: "))
    player["aces"] = int(input("Enter aces: "))
    player["digs"] = int(input("Enter digs: "))

# Function will display player stats
def view_player():
    number = int(input("Enter jersey number: "))
    player = find_player(number)

    if player is None:
        print("Player not found.")
        return

    print("\n----- PLAYER STATS -----")
    print("Player Name: ", player["name"])
    print("Jersey Number: ", player["number"])
    print("Kills: ", player["kills"])
    print("Attack Errors: ", player["errors"])
    print("Attack Attempts: ", player["attempts"])
    print("Service Aces: ", player["aces"])
    print("Digs: ", player["digs"])
    print("-------------------------")

# Function will update selected stats
def update_stats():
    number = int(input("Enter jersey number: "))
    player = find_player(number)

    if player is None:
        print("Player not found.")
        return

    print("\nUpdating statistics for", player["name"])
    print("Available statistics:")
    print("kills")
    print("errors")
    print("attempts")
    print("aces")
    print("digs")

    stat = input("Which statistic would you like to update? ")

    if stat in ["kills", "errors", "attempts", "aces", "digs"]:
        print("Current value: ", player[stat])
        player[stat] = int(input("Enter new value: "))
        print("Statistic updated successfully.")
    else:
        print("Invalid statistic.")

# Function will calculate player's hitting percentage
def calc_hitpercent():
    number = int(input("Enter jersey number: "))
    player = find_player(number)

    if player is None:
        print("Player not found.")
        return
    kills = player["kills"]
    errors = player["errors"]
    attempts = player["attempts"]

    if attempts == 0:
        hitpercent = 0.0
    else:
        hitpercent = (kills - errors) / attempts

    print("\n----- HITTING PERCENTAGE -----")
    print("Player Name: ", player["name"])
    print("Jersey Number: ", player["number"])
    print(f"Hitting Percentage: {hitpercent:.3f}")
    print("-------------------------------")

# Function will save player records to a CSV file
def save_players():
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = [
            "name", "number", "kills", "errors", "attempts", "aces" , "digs"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(players)

    print("Player statistics saved successfully!")

def load_players():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                player = {
                    "name": row["name"],
                    "number": int(row["number"]),
                    "kills": int(row["kills"]),
                    "errors": int(row["errors"]),
                    "attempts": int(row["attempts"]),
                    "aces": int(row["aces"]),
                    "digs": int(row["digs"])
                }

                players.append(player)

            print("Player statistics loaded successfully!")
    except FileNotFoundError:
        print("No saved records found. Starting with an empty roster.")

def main_menu():
    while True:
        print("\n===== VOLLEYBALL STAT TRACKER =====")
        print("1. Add player")
        print("2. Enter statistics")
        print("3. View player stats")
        print("4. Update player stats")
        print("5. View hitting percentage")
        print("6. Save and Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_player()

        elif choice == "2":
            enter_stats()

        elif choice == "3":
            view_player()

        elif choice == "4":
            update_stats()

        elif choice == "5":
            calc_hitpercent()

        elif choice == "6":
            save_players()
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please try again.")

load_players()
main_menu()