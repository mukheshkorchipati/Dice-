import random

print("Dice Roller")
while True:
    roll = input("Press Enter to roll the dice or 'q' to quit: ")
    if roll.lower() == "q":
        break
    dice = random.randint(1, 6)
    print("You rolled a", dice)