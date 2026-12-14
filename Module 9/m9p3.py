

def calculateMPG(miles, gallons):
    mpg = miles / gallons
    return mpg


tripCount = 0

city = input('Enter destination city (STOP to end): ')

while city != 'STOP':
    miles = float(input('Enter miles traveled: '))
    gallons = float(input('Enter gallons used: '))

    mpg = calculateMPG(miles, gallons)

    print(f'\n{"Destination":<18}{"Miles":>12}{"MPG":>12}')
    print(f'{city:<18}{miles:>12.2f}{mpg:>12.2f}')

    tripCount = tripCount + 1

    city = input('\nEnter destination city (STOP to end): ')

print(f'\nTotal Number of Trips: {tripCount}')
