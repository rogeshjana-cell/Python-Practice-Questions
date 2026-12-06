
n = int(input())

codes = input().split()

prices = {
    "T": 10,
    "C": 15,
    "S": 12,
    "V": 8,
    "P": 20
}

counts = {
    "T": 0,
    "C": 0,
    "S": 0,
    "V": 0,
    "P": 0
}

invalid = 0
total = 0

for code in codes:
    code = code.upper()

    if code in prices:
        counts[code] += 1
        total += prices[code]
    else:
        invalid += 1

for code in prices:
    print(code, counts[code])

print("Invalid", invalid)
print("Total", total)
