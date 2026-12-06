
players = int(input())
n = int(input())

words = input().split()

used = set()
previous_word = ""
longest_word = ""

for i in range(n):

    word = words[i]
    current = word.lower()

    player = (i % players) + 1
    turn = i + 1

    if len(word) < 3:
        print("Player", player, "loses at turn", turn, ": TOO SHORT")
        break

    if previous_word != "" and current[0] != previous_word[-1]:
        print("Player", player, "loses at turn", turn, ": WRONG START")
        break

    if current in used:
        print("Player", player, "loses at turn", turn, ": REPEATED")
        break

    used.add(current)

    if len(word) > len(longest_word):
        longest_word = word

    previous_word = current

else:
    print("No one lost. Longest word:", longest_word)
