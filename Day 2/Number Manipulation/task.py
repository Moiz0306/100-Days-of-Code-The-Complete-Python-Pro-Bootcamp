bmi = 84 / 1.65 ** 2
print(bmi)

print(int(bmi))     # it doesn't round it, it only removes all decimals

print(round(bmi))

print(round(bmi, 2))


score = 0

# User scores a point
score += 2
print(score)

# f-strings
score = 0
height = 1.7
is_winning = True

print(f"Your score is = {score}, your height is = {height}. And that you are winning is {is_winning}.")