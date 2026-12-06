
n = int(input())

inside = {}
total_collected = 0

for i in range(n):
    action, car, time = input().split()

    hour, minute = map(int, time.split(":"))
    current_time = hour * 60 + minute

    if action == "IN":

        if car in inside:
            print("ALREADY INSIDE")
        else:
            inside[car] = current_time

    elif action == "OUT":

        if car not in inside:
            print("NOT FOUND")
        else:
            entry_time = inside.pop(car)

            duration = current_time - entry_time

            if duration <= 60:
                fee = 20
            else:
                extra_hours = (duration - 1) // 60
                fee = 20 + extra_hours * 10

            total_collected += fee

            print(car, duration, fee)

print("Still Inside", len(inside))
print("Total Collected", total_collected)
