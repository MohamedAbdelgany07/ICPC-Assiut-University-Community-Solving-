password = 1999
x = int(input(''))
while password:
    if x == password:
        print('Correct')
        break
    else:
        print('Wrong')
        x = int(input(''))