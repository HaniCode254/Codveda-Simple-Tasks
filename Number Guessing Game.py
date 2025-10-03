import random

smallest_value = 1
largest_value = 100
answer = random. randint(smallest_value, largest_value)

guesses = 0
is_running = True

print ("Number Guessing Game in Python")
print (f"select a number between {smallest_value} and {largest_value}")
while is_running:
    guess = input ("Enter your guess: ")
    if guess.isdigit ():
        guess = int(guess)
        guesses += 1
        
        if guess < smallest_value or guess > largest_value:
            print ("NUMBER NOT WITHIN RANGE!")
            print (f"select a number between {smallest_value} and {largest_value}")
        elif guess < answer:
            print ("Too small! Try again!")
        elif guess > answer:
            print ("Too large! Try again!")
        else:
            print(f"CORRECT! The answer is {answer}")   
            print (f"Took you: {guesses} number of guesses")
            is_running = False
    else:
        print ("GUESS NOT VALID!")
        print (f"select a number between {smallest_value} and {largest_value}")
        