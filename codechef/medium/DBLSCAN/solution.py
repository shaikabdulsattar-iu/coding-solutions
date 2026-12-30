# cook your dish here
n = int(input())
for i in range(n):
    a,b = map(int,input().split())
    s = list(map(int,input().split()))
    f = b - sum(s)
    if s.count(f) == 1:
        print("yes")
    else:
        print("no")
    