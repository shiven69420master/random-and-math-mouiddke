import random

number= random.randint(10, 69)
print("I will generate a random number, so if you guess it, i will srop")

while True:
    guess=int(input("Give me your best guess! : "))
    if number == guess:
        print("No skill issue, your guess is correct")
        break
    else:
        print("Skill lssue hahahahahahahahaqhahahahahahahahahqah")