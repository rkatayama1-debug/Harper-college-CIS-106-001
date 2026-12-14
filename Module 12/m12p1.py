
def displayNames(names):
    print('\nNames in Original Order:')

    for i in range(10):
        print(names[i])


def displayReverse(names):
    print('\nNames in Reverse Order:')

    for i in range(9, -1, -1):
        print(names[i])


names = ['Smith', 'Jones', 'Brown', 'Davis', 'Wilson',
         'Miller', 'Taylor', 'Anderson', 'Thomas', 'Jackson']

displayNames(names)
displayReverse(names)
