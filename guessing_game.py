import random

num = random.randint(1, 10)
count = 0
limit = 3

while count < limit:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number")
        continue
    count += 1

    if guess > num:
        print("Too high, guess lower")
    elif guess < num:
        print("Too low, guess higher")
    else:
        print(
            f"Congratulation, you guessed the correct number in {count} attempt(s)!")
        break
else:
    print(f"😒 Game Over, you finished your attempts, correct number was {num}.")
