
# Online Python - IDE, Editor, Compiler, Interpreter

def calculateTotal(qty, unitPrice):
    total = qty * unitPrice

    if total > 10000:
        total = total * 0.90

    return total


totalExtPrice = 0

qty = int(input('Enter quantity (0 to stop): '))

while qty != 0:
    unitPrice = float(input('Enter unit price: '))

    extPrice = calculateTotal(qty, unitPrice)

    print(f'\n{"Quantity":<12}{"Price":>12}{"Ext Price":>15}')

    priceString = "$" + "{:,.2f}".format(unitPrice)
    extPriceString = "$" + "{:,.2f}".format(extPrice)

    print(f'{qty:<12}{priceString:>12}{extPriceString:>15}')

    totalExtPrice = totalExtPrice + extPrice

    qty = int(input('\nEnter quantity (0 to stop): '))

print(f'\nTotal Extended Price: ${totalExtPrice:,.2f}')
