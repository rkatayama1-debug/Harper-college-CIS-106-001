

def calculateTotal(qty, unitPrice):
    global total
    global tax

    total = qty * unitPrice
    tax = total * 0.07


qty = int(input('Enter quantity: '))
unitPrice = float(input('Enter unit price: '))

calculateTotal(qty, unitPrice)

print('\nTotal: $' + '{:,.2f}'.format(total))
print('Tax: $' + '{:,.2f}'.format(tax))
