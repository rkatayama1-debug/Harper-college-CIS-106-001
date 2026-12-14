

def displayPlayers(names, averages):
    print('\nPlayer List')

    for i in range(10):
        print(names[i], averages[i])


def searchPlayer(names, averages, searchName):
    found = False

    for i in range(10):
        if names[i] == searchName:
            print('\nPlayer Found')
            print('Last Name:', names[i])
            print('Batting Average:', averages[i])
            found = True

    if found == False:
        print('\nName not found')


names = []
averages = []
file = open('players.txt', 'r')

for line in file:
    if line.strip() != '':
        data = line.strip().split(',')

        if len(data) == 2:
            names.append(data[0])
            averages.append(float(data[1]))

file.close()

displayPlayers(names, averages)

searchName = input('\nEnter player last name (STOP to end): ')

while searchName != 'STOP':
    searchPlayer(names, averages, searchName)

    searchName = input('\nEnter player last name (STOP to end): ')
