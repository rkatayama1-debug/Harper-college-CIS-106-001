


def calculateWalls(length, width, height):
    wallArea = (2 * length * height) + (2 * width * height)
    return wallArea


answer = input('Do you want to calculate paint? (Yes or No): ').upper()

while answer == 'YES':
    length = float(input('Enter room length: '))
    width = float(input('Enter room width: '))
    height = float(input('Enter room height: '))

    wallArea = calculateWalls(length, width, height)

    gallons = wallArea / 50

    print('\nWall Square Footage:', wallArea)
    print('Gallons of Paint Needed:', gallons)

    answer = input('\nDo you want to enter another room? (Yes or No): ').upper()
