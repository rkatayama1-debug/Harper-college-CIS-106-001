


def calculateScores(score1, score2, score3):
    total = score1 + score2 + score3
    average = total / 3

    return total, average


lastName = input('Enter student last name: ')
score1 = float(input('Enter first exam score: '))
score2 = float(input('Enter second exam score: '))
score3 = float(input('Enter third exam score: '))

total, average = calculateScores(score1, score2, score3)

print('\nStudent:', lastName)
print('Total Points:', total)
print('Average Exam Score:', average)
