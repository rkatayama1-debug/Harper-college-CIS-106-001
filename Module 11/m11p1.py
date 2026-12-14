
# Online Python - IDE, Editor, Compiler, Interpreter

def calculateDiscount(qty, price, discountRate):
    total = qty * price
    discountAmount = total * discountRate
    discountedPrice = total - discountAmount

    return discountAmount, discountedPrice


qty = int(input('Enter quantity: '))
price = float(input('Enter price: '))
discountRate = float(input('Enter discount rate (example 0.10): '))

discountAmount, discountedPrice = calculateDiscount(qty, price, discountRate)

print('\nQuantity:', qty)
print('Price: $' + '{:,.2f}'.format(price))
print('Discount Amount: $' + '{:,.2f}'.format(discountAmount))
print('Discounted Price: $' + '{:,.2f}'.format(discountedPrice))
