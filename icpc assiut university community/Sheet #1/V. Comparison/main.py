A,B,C = input().split()
A = int(A)
B = str(B)
C = int(C)
if B == '>': # A > C
    if A > C:
        print('Right')
    else:
        print('Wrong')
elif B == '<': # A < C
    if A < C:
        print('Right')
    else:
        print('Wrong')
elif B == '=': # A = C
    if A == C:
        print('Right')
    else:
        print('Wrong')