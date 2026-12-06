
s = input().strip()

required = len(set(s))

left = 0
seen = {}

best_length = len(s) + 1
best_start = 0

for right in range(len(s)):
    ch = s[right]
    seen[ch] = seen.get(ch, 0) + 1

    while len(seen) == required:
        current_length = right - left + 1

        if current_length < best_length:
            best_length = current_length
            best_start = left

        left_char = s[left]
        seen[left_char] -= 1

        if seen[left_char] == 0:
            del seen[left_char]

        left += 1

print(best_length, best_start + 1)
print(s[best_start:best_start + best_length])
