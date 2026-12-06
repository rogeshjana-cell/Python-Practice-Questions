
def is_palindrome(number):
    left = 0
    right = 5

    while left < right:
        if number[left] != number[right]:
            return False

        left += 1
        right -= 1

    return True


t = int(input())

for _ in range(t):
    reading = input().strip()

    current = int(reading)
    distance = 0

    while True:
        current = (current + 1) % 1000000
        distance += 1

        next_reading = str(current).zfill(6)

        if is_palindrome(next_reading):
            print(next_reading, distance)
            break
