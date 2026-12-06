
n = int(input())

total_fine = 0

for i in range(n):
    name, taken, returned = input().split()

    taken = int(taken)
    returned = int(returned)

    if returned < taken:
        print(name, "INVALID")
        continue

    days = returned - taken

    if days <= 14:
        fine = 0

    elif days <= 21:
        fine = (days - 14) * 2

    else:
        fine = 14 + (days - 21) * 5

    fine = min(fine, 100)

    total_fine += fine

    print(name, days, fine)

print("Total", total_fine)
