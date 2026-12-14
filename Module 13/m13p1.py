
students = {
    'Smith': 85,
    'Johnson': 92,
    'Williams': 78,
    'Brown': 95,
    'Jones': 88
}

total = 0

print(f'{"Student Name":<20}{"Grade":>10}')
print('-' * 30)

for name in students:
    print(f'{name:<20}{students[name]:>10}')
    total = total + students[name]

average = total / len(students)

print('-' * 30)
print(f'{"Class Average":<20}{average:>10.2f}')
