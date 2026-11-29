unit = input()
if unit.islower():
    print('ALPHA\nIS SMALL')
elif unit.isdigit():
    print('IS DIGIT')
elif unit.isupper():
    print('ALPHA\nIS CAPITAL')