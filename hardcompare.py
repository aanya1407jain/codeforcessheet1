import math
a,b,c,d = input().split()
a = int(a)
b = int(b)
c = int(c)
d = int(d)
ans1 =b * math.log(a)
ans2 = d * math.log(c)
if ans1 > ans2:
    print("YES")
else :
    print("NO")