

tuitionRates = {
    'I': 250,
    'O': 500,
    'X': 800,
    'G': 250
}


class Student:
    def __init__(self, firstName, lastName, districtCode, credits):
        self.firstName = firstName
        self.lastName = lastName
        self.districtCode = districtCode
        self.credits = credits

    def calculateTuition(self):
        rate = tuitionRates[self.districtCode]
        tuition = self.credits * rate
        return tuition


student1 = Student('John', 'Smith', 'I', 12)
student2 = Student('Mary', 'Johnson', 'O', 9)
student3 = Student('David', 'Brown', 'X', 12)
student4 = Student('Sarah', 'Jones', 'G', 15)

students = [student1, student2, student3, student4]

print('\nStudent Tuition Information')
print('-' * 60)

for student in students:
    tuition = student.calculateTuition()

    print('Name:', student.firstName, student.lastName)
    print('District Code:', student.districtCode)
    print('Credits:', student.credits)
    print('Tuition: $' + '{:,.2f}'.format(tuition))
    print('-' * 60)
