from datetime import date, datetime
from objects import Lineup, Player
from db import read_players, write_players
import ui


def get_game_date():
    """
    Ask user for game date in YYYY-MM-DD format.
    Validate format.
    Return a datetime.date object or None.
    """
    game_input = input("Enter next game date (YYYY-MM-DD) or press Enter to skip: ")

    if game_input == "":
        return None

    try:
        game_date = datetime.strptime(game_input, "%Y-%m-%d").date()
        return game_date
    except ValueError:
        print("Invalid date format. Skipping game date.")
        return None

def display_header(game_date):
    print("=" * 64)
    print("Baseball Team Manager")
    print(f"CURRENT DATE: {date.today()}")

    if game_date:
        print(f"GAME DATE: {game_date}")
        days_until = (game_date - date.today()).days
        if days_until > 0:
            print(f"DAYS UNTIL GAME: {days_until}")

    print("=" * 64)


def main():
    lineup = Lineup()

    # Load existing players from CSV
    players = read_players()
    for player in players:
        lineup.add_player(player)

    # Ask for next game date
    game_date = get_game_date()

    while True:
        display_header(game_date)
        ui.display_menu()

        choice = input("Menu option: ")

        # ---------------- DISPLAY LINEUP ----------------
        if choice == "1":
            ui.display_lineup(lineup)

        # ---------------- ADD PLAYER ----------------
        elif choice == "2":
            first = input("First name: ")
            last = input("Last name: ")

            # Position validation
            while True:
                pos = input("Position: ").upper()
                if pos in ui.POSITIONS:
                    break
                print("Invalid position. Please enter a valid position.")

            # Stats validation
            while True:
                try:
                    at_bats = int(input("At bats: "))
                    hits = int(input("Hits: "))

                    if at_bats < 0 or hits < 0:
                        print("Numbers cannot be negative.")
                    elif hits > at_bats:
                        print("Hits cannot be greater than at bats.")
                    else:
                        break
                except ValueError:
                    print("Invalid integer. Try again.")

            player = Player(first, last, pos, at_bats, hits)
            lineup.add_player(player)
            write_players(lineup)
            print(f"{player.full_name} was added.")

        # ---------------- REMOVE PLAYER ----------------
        elif choice == "3":
            try:
                number = int(input("Lineup number to remove: "))
                removed = lineup.remove_player(number - 1)
                write_players(lineup)
                print(f"{removed.full_name} was removed.")
            except (ValueError, IndexError):
                print("Invalid lineup number.")

        # ---------------- MOVE PLAYER ----------------
        elif choice == "4":
            try:
                old = int(input("Current lineup number: ")) - 1
                new = int(input("New lineup number: ")) - 1
                lineup.move_player(old, new)
                write_players(lineup)
                print("Player moved successfully.")
            except (ValueError, IndexError):
                print("Invalid lineup number.")

        # ---------------- EDIT POSITION ----------------
        elif choice == "5":
            try:
                number = int(input("Lineup number: ")) - 1
                player = lineup.get_player(number)

                print(f"You selected {player.full_name} POS={player.position}")

                while True:
                    new_pos = input("New position: ").upper()
                    if new_pos in ui.POSITIONS:
                        break
                    print("Invalid position.")

                lineup.edit_position(number, new_pos)
                write_players(lineup)
                print("Position updated.")

            except (ValueError, IndexError):
                print("Invalid lineup number.")

        # ---------------- EDIT STATS ----------------
        elif choice == "6":
            try:
                number = int(input("Lineup number: ")) - 1

                while True:
                    try:
                        at_bats = int(input("New at bats: "))
                        hits = int(input("New hits: "))

                        if at_bats < 0 or hits < 0:
                            print("Numbers cannot be negative.")
                        elif hits > at_bats:
                            print("Hits cannot exceed at bats.")
                        else:
                            break
                    except ValueError:
                        print("Invalid integer.")

                lineup.edit_stats(number, at_bats, hits)
                write_players(lineup)
                print("Stats updated.")

            except (ValueError, IndexError):
                print("Invalid lineup number.")

        # ---------------- EXIT ----------------
        elif choice == "7":
            write_players(lineup)
            print("Bye!")
            break

        else:
            print("Invalid menu option.")


if __name__ == "__main__":
    main()