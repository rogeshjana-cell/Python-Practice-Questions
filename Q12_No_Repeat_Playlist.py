
n = int(input())

songs = input().split()

last_seen = {}

start = 0
best_start = 0
best_length = 0

for i in range(n):
    song = songs[i].lower()

    if song in last_seen and last_seen[song] >= start:
        start = last_seen[song] + 1

    last_seen[song] = i

    current_length = i - start + 1

    if current_length > best_length:
        best_length = current_length
        best_start = start

print(best_length)

print(*songs[best_start:best_start + best_length])
