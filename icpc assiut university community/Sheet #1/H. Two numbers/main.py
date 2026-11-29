import math
data = input().split()
A = int(data[0])
B = int(data[1])
ans_floor= math.floor(A/B)
ans_ceil= math.ceil(A/B)
X= int((A/B)+.5)
ans_round=round(X)

print(f'floor {A} / {B} = {ans_floor}')
print(f'ceil {A} / {B} = {ans_ceil}')
print(f'round {A} / {B} = {ans_round}')