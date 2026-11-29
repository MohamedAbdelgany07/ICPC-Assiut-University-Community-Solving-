num = int(input(''))
found = False
for x in range(1,num+1) :
    if x % 2 ==0:
        found = True
        print(x)
if found == False:
    print(-1)