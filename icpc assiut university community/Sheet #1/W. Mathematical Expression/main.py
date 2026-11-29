A,B,C,D,E = input().split() # 10 + 15 = 10
A = int(A)
B = str(B)
C = int(C)
D = str(D)
E = int(E)
if B == '+':
    if A + C == E:
        print('Yes')
    else:
        print(A+C)
elif B == '-':
    if A - C == E:
        print('Yes')
    else:
        print(A-C)
elif B =='*':
    if A * C == E:
        print('Yes')
    else:
        print(A*C)