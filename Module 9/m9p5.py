


def calculateTuition(creditHours, districtCode):
    if districtCode == 'I':
        tuition = creditHours * 250
    elif districtCode == 'O':
        tuition = creditHours * 550

    return tuition


totalTuition = 0

lastName = input('Enter student last name (STOP to end): ')

while lastName != 'STOP':
    creditHours = int(input('Enter credit hours: '))
    districtCode = input('Enter district code (I or O): ').upper()

    tuition = calculateTuition(creditHours, districtCode)

    print('\nStudent:', lastName)
    print('Tuition Owed: $' + '{:,.2f}'.format(tuition))

    totalTuition = totalTuition + tuition

    lastName = input('\nEnter student last name (STOP to end): ')

print('\nTotal Tuition Owed: $' + '{:,.2f}'.format(totalTuition))
