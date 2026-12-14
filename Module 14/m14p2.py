
class Student:
    def __init__(self, firstName, lastName, districtCode, credits):
        self.firstName = firstName
        self.lastName = lastName
        self.districtCode = districtCode
        self.credits = credits

    def calculateTuition(self):
        if self.districtCode == 'I':
            tuition = self.credits * 250
        else:
            tuition = self.credits * 500

        return tuition


firstName = input('Enter first name: ')
lastName = input('Enter last name: ')
districtCode = input('Enter district code (I or O): ')
credits = int(input('Enter enrolled credits: '))

student = Student(firstName, lastName, districtCode, credits)

tuition = student.calculateTuition()

print('\nStudent Information')
print('First Name:', student.firstName)
print('Last Name:', student.lastName)
print('District Code:', student.districtCode)
print('Enrolled Credits:', student.credits)
print('Tuition Owed: $' + '{:,.2f}'.format(tuition))
