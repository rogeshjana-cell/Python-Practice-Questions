
capacity = int(input())
n = int(input())

weights = list(map(int, input().split()))

total = 0
inside = 0

for weight in weights:
    if total + weight <= capacity:
        total += weight
        inside += 1
    else:
        break

waiting = n - inside

if waiting == 0:
    print("ALL IN", total)
else:
    print(inside, total, "WAITING", waiting)
