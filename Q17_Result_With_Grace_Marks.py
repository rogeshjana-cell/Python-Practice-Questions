
n = int(input())

topper_name = ""
topper_total = -1

for i in range(n):
    name = input().strip()

    marks = list(map(int, input().split()))

    failed = 0

    for j in range(5):
        if marks[j] < 35:
            failed += 1

    if failed == 1:
        for j in range(5):
            if marks[j] < 35 and marks[j] >= 30:
                marks[j] = 35

    if failed == 0 or (failed == 1 and min(marks) >= 35):
        result = "PASS"
    else:
        result = "FAIL"

    total = sum(marks)

    print(name, total, result)

    if result == "PASS" and total > topper_total:
        topper_total = total
        topper_name = name

if topper_name:
    print("Topper", topper_name, topper_total)
else:
    print("No Topper")
