
t = int(input())

for _ in range(t):
    code = list(input().strip())

    original = int("".join(code))

    i = len(code) - 2

    while i >= 0 and code[i] >= code[i + 1]:
        i -= 1

    if i == -1:
        print("NO UPGRADE")
        continue

    j = len(code) - 1

    while code[j] <= code[i]:
        j -= 1

    code[i], code[j] = code[j], code[i]

    code[i + 1:] = sorted(code[i + 1:])

    upgraded = "".join(code)

    difference = int(upgraded) - original

    print(upgraded, difference)
