A,B,C,D = map(int,input().split())
A = A % 100
B = B % 100
C = C % 100
D = D % 100
data = (A*C*D*B) % 100
print(f'{data:02d}')