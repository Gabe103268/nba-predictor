rockets_scores = [119, 110, 131, 116, 116, 124, 129, 110, 147, 125]

total = 0
for score in rockets_scores:
    total += score
average = total / len(rockets_scores)

print(" The Rockets Total Score:", total)  
print(" The RocketsHighest Score:", max(rockets_scores))

Rockets_opponents_scores = [114, 105, 93, 104, 104, 133, 104, 128, 119, 118]

for game_number, (rockets_score, opponent_score) in enumerate(
    zip(rockets_scores, Rockets_opponents_scores), start=1
):
    if rockets_score > opponent_score:
        print(f"Game {game_number}: Rockets won")
    elif rockets_score < opponent_score:
        print(f"Game {game_number}: Opponents won")
    else:
        print(f"Game {game_number}: Tie")