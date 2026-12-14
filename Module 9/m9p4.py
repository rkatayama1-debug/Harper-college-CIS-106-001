



def calculateRate(jobCode):
    if jobCode == 'L':
        rate = 25
    elif jobCode == 'A':
        rate = 30
    elif jobCode == 'J':
        rate = 50
    return rate


totalPay = 0

lastName = input('Enter employee last name (STOP to end): ')

while lastName != 'STOP':
    jobCode = input('Enter job code (L, A, J): ').upper()
    hours = float(input('Enter hours worked: '))

    rate = calculateRate(jobCode)

    if hours > 40:
        overtime = hours - 40
        grossPay = (40 * rate) + (overtime * rate * 1.5)
    else:
        grossPay = hours * rate

    print('\nEmployee:', lastName)
    print('Gross Pay: $' + '{:,.2f}'.format(grossPay))

    totalPay = totalPay + grossPay

    lastName = input('\nEnter employee last name (STOP to end): ')

print('\nTotal Gross Pay: $' + '{:,.2f}'.format(totalPay))
