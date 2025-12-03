a,s,b = input().split()
a = int(a)
b = int(b)
s = str(s)
if s == '<':
    if(a<b):
        print("Right")
    else:
        print("Wrong")
elif s == '>':
    if(a>b):
        print("Right")
    else:
        print("Wrong")
elif s == '=':
    if(a==b):
        print("Right")
    else:
        print("Wrong")