x = int(input(''))
years = 0
month = 0
day = 0
while  x >= 365:
    x -= 365
    years +=1
    if x < 365:
        while x > 30:
            x -= 30
            month += 1
while x < 365 and x >= 30:
    x -= 30
    month += 1
print(f'{years} years')
print(f'{month} months')
print(f'{x} days')