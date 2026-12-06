keypad = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz"
}

letters = {}

for key, chars in keypad.items():
    for i in range(len(chars)):
        letters[chars[i]] = key * (i + 1)

message = input()

result = []
total_time = 0
previous_key = ""

for ch in message:

    if ch == " ":
        result.append("0")
        total_time += 1
        previous_key = ""
    else:
        presses = letters[ch]
        current_key = presses[0]

        if current_key == previous_key:
            total_time += 2

        result.append(presses)
        total_time += len(presses)
        previous_key = current_key

print(" ".join(result))
print(total_time)