unit = input()
if unit.islower():
    unit = unit.upper()
    print(unit)
elif unit.isupper():
    unit = unit.lower()
    print(unit)
