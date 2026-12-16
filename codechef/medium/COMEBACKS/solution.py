# cook your dish here
n = int(input())
for i in range(n):
    a = int(input())
    l = list(map(int,input().split()))
    seen = set()
    count = 0
    for j in range(a):
        if l[j] != l[j-1] and l[j] in seen:
            count += 1
        seen.add(l[j])    
    print(count)        