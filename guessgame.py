import random
import time

lowest_num = 1
highest_num = 50
guesses = 0

print("""          --------------------------------------
         |                                     |
         | WELCOME TO THE NUMBER GUESSING GAME |
         |                                     |
         ---------------------------------------""")

user_num = int(input("Enter the number u want python to guess between 1 and 50: "))
print("--------------------------------------------")

while True:
    time.sleep(0.2)
    comp_guess = random.randint(lowest_num, highest_num)
    guesses += 1
    if comp_guess == user_num:
        print("--------------------------------------------")
        print(f"Yay! Python guessed your number correctly in {guesses} guesses!")
        break
    else:
        print("guess -", guesses, f"comp_guess: {comp_guess}")