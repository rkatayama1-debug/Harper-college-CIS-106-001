


def calculateAverage(score1, score2, score3, handicap):
    total = score1 + score2 + score3
    average = total / 3
    averageHandicap = average + handicap

    return average, averageHandicap


lastName = input('Enter bowler last name: ')
score1 = float(input('Enter first game score: '))
score2 = float(input('Enter second game score: '))
score3 = float(input('Enter third game score: '))
handicap = float(input('Enter handicap: '))

average, averageHandicap = calculateAverage(score1, score2, score3, handicap)

print('\nBowler:', lastName)
print('Average Score:', average)
print('Average With Handicap:', averageHandicap)
