A,B,C,D = map(int,input().split())
r1 = max(A,C)
r2 = min(B,D)
if r1 <= r2:
    print(f'{r1} {r2}')
else:
    print(-1)