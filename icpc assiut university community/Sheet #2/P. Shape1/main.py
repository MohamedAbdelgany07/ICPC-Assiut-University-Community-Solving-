#data = ['*','*','*']
#print(''.join(data))

x = int(input(''))
y = 0
data = ['*']
for i in range(x):
    data.append('*')
while True:
    if y == x:
        break
    elif y <= x :
        y +=1
        data.remove('*')
        print(''.join(data))