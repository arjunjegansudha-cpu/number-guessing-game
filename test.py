secret_num=27
attempts=5
print("Welcome to the number guessing game")
print("Guess the number between 0 and 50")
while attempts > 0:
    print("you have",attempts," left")
    guess=int(input("Enter your guess:"))
    if guess==secret_num:
        print("You got the number!")
        attempts=attempts-5
    else:
        print("Not quite")
        attempts=attempts-1