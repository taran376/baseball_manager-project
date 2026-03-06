import csv
from objects import Player

FILENAME = "players.csv"

def read_players():
    players = []
    try:
        with open(FILENAME, newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                player = Player(
                    row[0], row[1], row[2],
                    int(row[3]), int(row[4])
                )
                players.append(player)
    except FileNotFoundError:
        pass
    return players


def write_players(players):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        for player in players:
            writer.writerow([
                player.first_name,
                player.last_name,
                player.position,
                player.at_bats,
                player.hits
            ])