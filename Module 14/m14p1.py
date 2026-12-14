
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculateBonus(self, rate):
        bonus = self.salary * rate
        return bonus


name = input('Enter employee name: ')
salary = float(input('Enter employee salary: '))

employee = Employee(name, salary)

rate = float(input('Enter bonus rate (example 0.10): '))

bonus = employee.calculateBonus(rate)

print('\nEmployee Information')
print('Name:', employee.name)
print('Salary: $' + '{:,.2f}'.format(employee.salary))
print('Bonus: $' + '{:,.2f}'.format(bonus))
 
 