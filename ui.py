from datetime import date

POSITIONS = ("C", "1B", "2B", "3B", "SS", "LF", "CF", "RF", "P")

def display_menu():
    print("=" * 64)
    print("Baseball Team Manager")
    print(f"CURRENT DATE: {date.today()}")
    print("=" * 64)
    print("1 – Display lineup")
    print("2 – Add player")
    print("3 – Remove player")
    print("4 – Move player")
    print("5 – Edit player position")
    print("6 – Edit player stats")
    print("7 – Exit program")
    print("=" * 64)

def display_lineup(lineup):
    print(f"{'No':<3} {'Player':<20} {'POS':<5} {'AB':<6} {'H':<6} {'AVG':<6}")
    print("-" * 64)
    for i, player in enumerate(lineup, start=1):
        print(f"{i:<3} {player.full_name:<20} "
              f"{player.position:<5} "
              f"{player.at_bats:<6} "
              f"{player.hits:<6} "
              f"{player.batting_average:.3f}")