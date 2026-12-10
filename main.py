# IS Final Project

import csv
import os

players: list[dict] = []

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "data", "volleyball_stats.csv")


# AI Improvement 1: Validate nonnegative integer input
def get_valid_int(prompt):
    while True:
        try:
            value = int(input(prompt))

            if value < 0:
                print("Please enter a positive number.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a whole number.")


# AI Improvement 2: Validate volleyball attack stats
def validate_attack_stats(kills, errors, attempts):
    if kills + errors > attempts:
        print("Kills and errors cannot exceed total attempts.")
        return False

    return True


# Function will add player and their number to roster
def add_player():
    name = input("Enter player name: ").strip()

    while name == "":
        print("Player name cannot be empty.")
        name = input("Enter a player name: ").strip()

    number = get_valid_int("Enter jersey number: ")

    while find_player(number) is not None:
        print("This jersey number is already assigned.")
        number = get_valid_int("Enter a different jersey number: ")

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


# Function will find player by jersey number
def find_player(number):
    for player in players:
        if player["number"] == number:
            return player
    return None


# Function will ask for stats entry
def enter_stats():
    number = get_valid_int("Enter jersey number: ")
    player = find_player(number)

    if player is None:
        print("Player not found.")
        return

    print("Entering statistics for", player["name"])

    while True:
        kills = get_valid_int("Enter kills: ")
        errors = get_valid_int("Enter errors: ")
        attempts = get_valid_int("Enter attempts: ")

        if validate_attack_stats(kills, errors, attempts):
            break

        print("Please reenter the attack statistics.")

    player["kills"] = kills
    player["errors"] = errors
    player["attempts"] = attempts

    player["aces"] = get_valid_int("Enter aces: ")
    player["digs"] = get_valid_int("Enter digs: ")

    print("Statistic entered successfully!")


# Function will display player stats
def view_player():
    number = get_valid_int("Enter jersey number: ")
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
    number = get_valid_int("Enter jersey number: ")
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

    stat = input("Which statistic would you like to update? ").strip().lower()

    if stat in ["kills", "errors", "attempts", "aces", "digs"]:
        new_value = get_valid_int("Enter new value: ")

        updated_player = player.copy()
        updated_player[stat] = new_value

        if not validate_attack_stats(
                updated_player["kills"],
                updated_player["errors"],
                updated_player["attempts"],
        ):
            print("Update canceled. Original statistics retained.")
            return

        player[stat] = new_value
        print("Statistic updated successfully.")
    else:
        print("Invalid statistic.")


# Function will calculate player's hitting percentage
def calc_hitpercent():
    number = get_valid_int("Enter jersey number: ")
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
    try:
        os.makedirs(os.path.dirname(FILE_NAME), exist_ok=True)

        with open(FILE_NAME, "w", newline="") as file:
            fieldnames = [
                "name", "number", "kills", "errors", "attempts", "aces", "digs"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(players)

        print("Player statistics saved successfully!")
        return True
    except OSError:
        print("Error saving player statistics.")
        return False


def load_players():
    try:
        loaded_players = []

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

                loaded_players.append(player)
        players.clear()
        players.extend(loaded_players)

        print("Player statistics loaded successfully!")
        return True

    except FileNotFoundError:
        print("No saved records found. Starting with an empty roster.")
        return True

    except (ValueError, KeyError, TypeError, csv.Error):
        print("Error: The CSV file contains invalid data.")
        return False

    except OSError:
        print("Error accessing the CSV file.")
        return False


# AI Improvement: Display all registered players
def view_roster():
    if not 6players:
        print("No players have been added.")
        return
    print("\n===== TEAM ROSTER =====")

    for player in players:
        print(f'#{player["number"]} - {player["name"]}')

    print("Total players: ", len(players))
    print("=========================")


# Function establishes main menu
def main_menu():
    while True:
        print("\n===== VOLLEYBALL STAT TRACKER =====")
        print("1. Add player")
        print("2. Enter statistics")
        print("3. View player stats")
        print("4. Update player stats")
        print("5. View hitting percentage")
        print("6. View team roster")
        print("7. Save and Exit")

        choice = input("Select an option: ").strip()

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
            view_roster()

        elif choice == "7":
            if save_players():
                print("Goodbye!")
                break
            else:
                print("Save failed. Please try again.")

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    if load_players():
        main_menu()
    else:
        print("Application could not start. Please check the CSV file.")
