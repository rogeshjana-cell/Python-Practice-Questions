
n = int(input())

roll_numbers = list(map(int, input().split()))

seen = set()
proxy = 0

for roll in roll_numbers:

    if roll < 1 or roll > n:
        proxy += 1

    elif roll in seen:
        proxy += 1

    else:
        seen.add(roll)

absent = []

for i in range(1, n + 1):
    if i not in seen:
        absent.append(i)

if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", proxy)
