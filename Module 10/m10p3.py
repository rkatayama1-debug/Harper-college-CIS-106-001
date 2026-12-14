


def calculatePrice(msrp, make, model, electric):
    if electric == 'Y':
        discount = 0.30
    elif make == 'Honda' and model == 'Accord':
        discount = 0.10
    elif make == 'Toyota' and model == 'Rav4':
        discount = 0.15
    else:
        discount = 0.05

    newPrice = msrp - (msrp * discount)
    total = newPrice * 1.07

    return total


totalMSRP = 0
totalSales = 0

answer = input('Do you want to enter a car? (Yes or No): ').upper()

while answer == 'YES':
    make = input('Enter make: ').title()
    model = input('Enter model: ').title()
    electric = input('Is it an electric vehicle? (Y or N): ').upper()
    msrp = float(input('Enter MSRP: '))

    price = calculatePrice(msrp, make, model, electric)

    print('\nMake:', make)
    print('Model:', model)
    print('MSRP: $' + '{:,.2f}'.format(msrp))
    print('Out the Door Price: $' + '{:,.2f}'.format(price))

    totalMSRP = totalMSRP + msrp
    totalSales = totalSales + price

    answer = input('\nDo you want to enter another car? (Yes or No): ').upper()

print('\nTotal MSRP: $' + '{:,.2f}'.format(totalMSRP))
print('Total Sales Price: $' + '{:,.2f}'.format(totalSales))
