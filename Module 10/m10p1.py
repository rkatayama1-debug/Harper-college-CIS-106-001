


def calculateForecast(month, sales):
    if month == 'Jan' or month == 'Feb' or month == 'Mar':
        percent = 0.10
    elif month == 'Apr' or month == 'May' or month == 'Jun':
        percent = 0.15
    elif month == 'Jul' or month == 'Aug' or month == 'Sep':
        percent = 0.20
    else:
        percent = 0.25

    forecast = sales * (1 + percent)
    return forecast


answer = input('Do you want to enter sales? (Yes or No): ').upper()

while answer == 'YES':
    lastName = input('Enter last name: ')
    month = input('Enter month (Jan-Dec): ').title()
    sales = float(input('Enter sales: '))

    forecast = calculateForecast(month, sales)

    print('\nLast Name:', lastName)
    print('Next Month Forecast: $' + '{:,.2f}'.format(forecast))

    answer = input('\nDo you want to enter more sales? (Yes or No): ').upper()
