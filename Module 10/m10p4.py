


def calculateTicket(miles):
    if miles >= 30:
        price = 12
    elif miles >= 20:
        price = 10
    elif miles >= 10:
        price = 8
    else:
        price = 5

    return price


totalTickets = 0

answer = input('Do you want to enter a passenger? (Yes or No): ').upper()

while answer == 'YES':
    lastName = input('Enter last name: ')
    miles = float(input('Enter miles from downtown Chicago: '))

    price = calculateTicket(miles)

    print('\nPassenger:', lastName)
    print('Ticket Price: $' + '{:,.2f}'.format(price))

    totalTickets = totalTickets + price

    answer = input('\nDo you want to enter another passenger? (Yes or No): ').upper()

print('\nTotal Ticket Sales: $' + '{:,.2f}'.format(totalTickets))
