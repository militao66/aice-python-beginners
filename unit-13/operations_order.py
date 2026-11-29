
# Scenario: Calculating scores from base_score, bonus_hit and multiplier
base_score = 100
bonus_hits = 5
multiplier = 2

# calculating the score without parenthesis
result_without_parenthesis = base_score + bonus_hits * multiplier
# calculating the score with parenthesis
result_with_parenthesis = (base_score + bonus_hits) * multiplier

print(f"The score(without parenthesis): {result_without_parenthesis}")
print(f"The score(with parenthesis): {result_with_parenthesis}")

# Setting up a game using initial score of 100
score = 100

print("---- Space Shutters ----")
print(f"Your initial point is {score}, stay safe")

score+= 50
print(f"Amazing, you have just collected a gem, your score is {score}")

score-= 30
print(f"You just collided with a meteor, oop! you are down to {score}")

score*= 2
print(f"You just hit some powerup\n Score: {score}")

