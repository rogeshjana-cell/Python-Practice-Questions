
r, s = map(int, input().split())

n = int(input())

seats = []

for i in range(r):
    seats.append(["."] * s)

for i in range(n):

    command = input().split()

    if command[0] == "BOOK":

        row = ord(command[1]) - ord("A")
        start = int(command[2]) - 1
        count = int(command[3])

        if start < 0 or start + count > s:
            print("FAILED")
        elif all(seats[row][j] == "." for j in range(start, start + count)):
            for j in range(start, start + count):
                seats[row][j] = "X"

            print("BOOKED", command[1] + str(start + 1),
                  "to", command[1] + str(start + count))
        else:
            print("FAILED")

    elif command[0] == "BEST":

        count = int(command[1])
        booked = False

        for i in range(r):

            for j in range(s - count + 1):

                if all(seats[i][k] == "." for k in range(j, j + count)):

                    for k in range(j, j + count):
                        seats[i][k] = "X"

                    row_name = chr(ord("A") + i)

                    print("BEST", row_name + str(j + 1),
                          "to", row_name + str(j + count))

                    booked = True
                    break

            if booked:
                break

        if not booked:
            print("HOUSEFULL")

for i in range(r):
    print(chr(ord("A") + i), "".join(seats[i]))
