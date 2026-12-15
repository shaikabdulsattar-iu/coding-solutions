n = int(input().strip())
s = input().strip()

vowels = {'a', 'e', 'i', 'o', 'u'}
count = sum(1 for ch in s if ch in vowels)

print(count)