data = input().split()
A = int(data[0])
B = int(data[1])
if (A%B ==0) or (B%A ==0):
    print('Multiples')
else:
    print('No Multiples')