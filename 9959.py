n = int(input())
a=list(map(int,input().split()))
b=[]
for i in range(n):
    if a[i]%5 == 0:
        b.append(a[i])
if len(b)>0:
    print(len(b))
    print(*b[::-1])
else:
    print("NO")