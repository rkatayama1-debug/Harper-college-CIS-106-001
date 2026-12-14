
def displayPlayers(players):
    print('\nPlayer Batting Averages')
    print(f'{"Player Name":<20}{"Batting Average":>15}')
    print('-' * 35)

    for name in players:
        print(f'{name:<20}{players[name]:>15.3f}')


players = {}

file = open('players.txt', 'r')

for line in file:
    data = line.strip().split(',')

    if len(data) == 2:
        players[data[0]] = float(data[1])

file.close()

displayPlayers(players)
