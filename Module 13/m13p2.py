
def createAverages(students):
    averages = []

    for name in students:
        total = 0

        for i in range(3):
            total = total + students[name][i]

        average = total / 3
        averages.append([name, average])

    return averages


students = {
    'Smith': [85, 90, 88],
    'Johnson': [92, 87, 95],
    'Williams': [78, 82, 80],
    'Brown': [95, 93, 97],
    'Jones': [88, 85, 90]
}

averages = createAverages(students)

print('\nStudent Grade Averages')
print(f'{"Student Name":<20}{"Average":>10}')
print('-' * 30)

for i in range(len(averages)):
    print(f'{averages[i][0]:<20}{averages[i][1]:>10.2f}')

grade1Total = 0
grade2Total = 0
grade3Total = 0

for name in students:
    grade1Total = grade1Total + students[name][0]
    grade2Total = grade2Total + students[name][1]
    grade3Total = grade3Total + students[name][2]

classAverage1 = grade1Total / len(students)
classAverage2 = grade2Total / len(students)
classAverage3 = grade3Total / len(students)

print('\nClass Averages')
print('Grade 1 Average:', format(classAverage1, '.2f'))
print('Grade 2 Average:', format(classAverage2, '.2f'))
print('Grade 3 Average:', format(classAverage3, '.2f'))
