
def displayNames(names, scores):
    print('\nNames and Exam Scores:')

    for i in range(10):
        print(names[i], scores[i])


def displayReverse(names, scores):
    print('\nNames and Exam Scores in Reverse:')

    for i in range(9, -1, -1):
        print(names[i], scores[i])


names = ['Smith', 'Jones', 'Brown', 'Davis', 'Wilson',
         'Miller', 'Taylor', 'Anderson', 'Thomas', 'Jackson']

scores = [85, 92, 78, 88, 95, 81, 90, 76, 84, 89]

displayNames(names, scores)
displayReverse(names, scores)
