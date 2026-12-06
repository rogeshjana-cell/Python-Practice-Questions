
balls = input().split()

total_runs = 0
total_wickets = 0
over_runs = 0
legal_balls = 0
over_number = 1

for ball in balls:

    if ball == "W":
        total_wickets += 1
        legal_balls += 1

    elif ball == "Wd" or ball == "Nb":
        over_runs += 1
        total_runs += 1

    else:
        runs = int(ball)
        over_runs += runs
        total_runs += runs
        legal_balls += 1

    if legal_balls == 6:
        print("Over", over_number, ":", over_runs,
              "runs, Score", str(total_runs) + "/" + str(total_wickets))

        over_number += 1
        over_runs = 0
        legal_balls = 0

if legal_balls > 0:
    print("Over", over_number, "(" + str(legal_balls) + " balls):",
          over_runs, "runs, Score",
          str(total_runs) + "/" + str(total_wickets))
