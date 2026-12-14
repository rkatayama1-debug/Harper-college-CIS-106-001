

def calculateAverage(hits, atBats):
    average = hits / atBats
    return average


playerCount = 0

lastName = input('Enter player last name (STOP to end): ')

while lastName != 'STOP':
    hits = int(input('Enter number of hits: '))
    atBats = int(input('Enter number of at bats: '))

    average = calculateAverage(hits, atBats)

    print(f'\n{"Last Name":<15}{"Batting Average":>18}')
    print(f'{lastName:<15}{average:>18.3f}')

    playerCount = playerCount + 1

    lastName = input('\nEnter player last name (STOP to end): ')

print(f'\nTotal Number of Players: {playerCount}')
