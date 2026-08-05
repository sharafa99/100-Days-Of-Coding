print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

print("You're at a cross road. Where do you want to go?")

dir1 = input('   Type "left" or "right"\n')

if dir1 == "left" or dir1 == "Left" or dir1 == "LEFT":
    print("You've come to a lake. There is an island in the middle of the lake.")

    dir2 = input('   Type "wait" to wait for a boat. Type "swim" to swim across\n')
    if dir2 == "wait" or dir2 == "Wait" or dir2 == "WAIT":
        print("Your arrive at the island unharmed. There is a house with 3 doors.")
        dir3 = input('   One red, one yellow and one blue. Which color do you choose?\n')
        if dir3 == "red" or dir3 == "Red" or dir3 == "RED":
            print("It's a room full of fire. Game Over.")

        elif dir3 == "yellow" or dir3 == "Yellow" or dir3 == "YELLOW":
            print("You found the treasure! You Win!")

        elif dir3 == "blue" or dir3 == "Blue" or dir3 == "BLUE":
            print("You enter a room of beasts. Game Over.")

        else :
            print("You choose a door that doesn't exist. Game Over.")

    elif dir2 == "swim" or dir2 == "Swim" or dir2 == "SWIM":
        print("You get attacked by an angry trout. Game Over.")

    else:
        print("You choose an absord choice thus, Game Over.")

elif dir1 == "right" or dir1 == "Right" or dir1 == "RIGHT":
    print("You fell into a hole. Game Over.")

else:
    print("you choose an invalid direction thus, Game Over.")









