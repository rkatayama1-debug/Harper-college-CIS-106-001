
def displayHighLow(names, scores):
    high = 0
    low = 999
    highIndex = 0
    lowIndex = 0

    for i in range(len(scores)):
        if scores[i] > high:
            high = scores[i]
            highIndex = i

        if scores[i] < low:
            low = scores[i]
            lowIndex = i

    print('\nHighest Score:')
    print(names[highIndex], high)

    print('\nLowest Score:')
    print(names[lowIndex], low)


names = []
scores = []

file = open('scores.txt', 'r')

for line in file:
    
    data = line.strip().split(',')
names.append(data[0])
scores.append(int(data[1]))
    
file.close()

displayHighLow(names, scores)
