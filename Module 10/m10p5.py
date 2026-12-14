


def calculateValue(county, marketValue):
    if county == 'Cook':
        percent = 0.90
    elif county == 'DuPage':
        percent = 0.80
    elif county == 'McHenry':
        percent = 0.75
    elif county == 'Kane':
        percent = 0.60
    else:
        percent = 0.70

    assessedValue = marketValue * percent
    return assessedValue


totalMarket = 0
totalAssessed = 0

answer = input('Do you want to enter a home? (Yes or No): ').upper()

while answer == 'YES':
    county = input('Enter county: ').title()
    marketValue = float(input('Enter market value: '))

    assessedValue = calculateValue(county, marketValue)

    print('\nCounty:', county)
    print('Market Value: $' + '{:,.2f}'.format(marketValue))
    print('Assessed Value: $' + '{:,.2f}'.format(assessedValue))

    totalMarket = totalMarket + marketValue
    totalAssessed = totalAssessed + assessedValue

    answer = input('\nDo you want to enter another home? (Yes or No): ').upper()

print('\nTotal Market Value: $' + '{:,.2f}'.format(totalMarket))
print('Total Assessed Value: $' + '{:,.2f}'.format(totalAssessed))
