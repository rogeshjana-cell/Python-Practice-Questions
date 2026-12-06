
n = int(input())

coaches = list(map(int, input().split()))

total = sum(coaches)

if total % n != 0:
    print(-1)

else:
    average = total // n

    balance = 0
    moves = 0

    for passengers in coaches:
        balance += passengers - average
        moves += abs(balance)

    print(moves)
