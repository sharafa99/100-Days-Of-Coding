import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

computerChoice = random.randint(0, 2)
while True:
    try:
        userChoice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n")) 
        if userChoice < 0 or userChoice > 2:
            raise Exception("Put in the ")
        else:
            break
    except Exception as e:
        print(e)

if userChoice == 0:
    print(rock)
    print("Computer Chose:")
    if computerChoice == 0:
        print(rock)
    elif computerChoice == 1:
        print(paper)
    else:
        print(scissors)

if userChoice == 1:
    print(paper)
    print("Computer Chose:")
    if computerChoice == 0:
        print(rock)
    elif computerChoice == 1:
        print(paper)
    else:
        print(scissors)

if userChoice == 2:
    print(scissors)
    print("Computer Chose:")
    if computerChoice == 0:
        print(rock)
    elif computerChoice == 1:
        print(paper)
    else:
        print(scissors)

if (userChoice != 0) or (userChoice !=1) or (userChoice != 2):
    print("You typed an invalid nuber. You loose")

if (userChoice == 0 and computerChoice == 0) or (userChoice == 1 and computerChoice == 1) or (userChoice == 2 and computerChoice == 2):
    print("Its a draw")

if (userChoice == 0 and computerChoice == 1) or ( userChoice == 1 and computerChoice == 2) or ( userChoice == 2 and computerChoice == 0):
    print("You Loose")

if (userChoice == 0 and computerChoice == 2)  or ( userChoice == 1 and computerChoice == 0) or ( userChoice == 2 and computerChoice == 1):
    print("You Wins")
