list = []
while len(list) < 5:
    number = int(input('Enter a number between 10 and 20: '))
    if number >= 10 and number <= 20:
        list.append(number)
    else:
        print('Outside the range')
for x in list:
    print(x)