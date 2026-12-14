


def calculateSales(sales):
    if sales > 100000:
        commission = sales * 0.10
    else:
        commission = sales * 0.05

    nextYearTarget = sales * 0.05

    return commission, nextYearTarget


lastName = input('Enter salesperson last name: ')
sales = float(input('Enter sales amount: '))

commission, nextYearTarget = calculateSales(sales)

print('\nSalesperson:', lastName)
print('Commission: $' + '{:,.2f}'.format(commission))
print('Next Year Target: $' + '{:,.2f}'.format(nextYearTarget))
