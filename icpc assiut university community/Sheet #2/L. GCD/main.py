data_A = []
data_B = []
A,B = map(int,input().split())
for x in range(A+1):
    data_A.append(x)
for y in range(B+1):
    data_B.append(y)
largest_num = min(data_B,data_A)
print(max(largest_num))
