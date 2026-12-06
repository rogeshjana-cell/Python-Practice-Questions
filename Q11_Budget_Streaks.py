
n, budget = map(int, input().split())

spending = list(map(int, input().split()))

frequency = {0: 1}
earliest = {0: -1}

prefix = 0
count = 0
longest = 0

for i in range(n):
    prefix += spending[i]

    needed = prefix - budget

    if needed in frequency:
        count += frequency[needed]

        length = i - earliest[needed]

        longest = max(longest, length)

    frequency[prefix] = frequency.get(prefix, 0) + 1

    if prefix not in earliest:
        earliest[prefix] = i

if count == 0:
    print("NO STREAK")
else:
    print(count, longest)
