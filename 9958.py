n = int(input())
a=list(map(int,input().split()))
b=[]
for i in range(n):
    if a[i]<0 and a[i]%2 != 0:
        b.append(a[i])
if len(b)>0:
    k=sum(b)/len(b)
    print(k)
else:
    print("NO")