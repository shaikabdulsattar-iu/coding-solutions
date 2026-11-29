def solve():
    t = int(input().strip())
    for _ in range(t):
        a, b, c = map(int, input().split())
        print("YES" if a > min(b, c) else "NO")

if __name__ == "__main__":
    solve()