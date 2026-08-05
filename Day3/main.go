package main

import (
	"fmt"
	"os"
)

func main() {
	var dir1 string
	var dir2 string
	var dir3 string
	data, err := os.ReadFile("treasure.txt")
	if err != nil {
		fmt.Println("Error:", err)
		return
	}

	treasure := string(data)
	fmt.Println(treasure)

	fmt.Println("Welcome to Treasure Island.")
	fmt.Println("Your mission is to find the treasure.")

	fmt.Println("You're at a cross road. Where do you want to go?\n  Type \"left\" or \"right\"")
	fmt.Scan(&dir1)
		if dir1 == "right" || dir1 == "Right" || dir1 == "RIGHT"{
			fmt.Println("You fell into a hole. Game Over.")
		}

		if dir1 == "left" || dir1 == "Left" || dir1 == "LEFT" {
			fmt.Println("You've come to a lake. There is an island in the middle of the lake.\n Type \"wait\" to wait for a boat. Type \"swim\" to swim across")
			fmt.Scan(&dir2)
			if dir2 == "swim" || dir2 == "Swim" || dir2 == "SWIM"{
				fmt.Println("You get attacked by an angry trout. Game Over.")
			}

			if dir2 == "wait" || dir2 == "Wait" || dir2 == "WAIT"{
				fmt.Println("Your arrive at the island unharmed. There is a house with 3 doors.\n One red, one yellow and one blue. Which color do you choose?")
				fmt.Scan(&dir3)
				if dir3 == "red" || dir3 == "Red" || dir3 == "RED"{
					fmt.Println("It's a room full of fire. Game Over.")
				}

				if dir3 == "yellow" || dir3 == "Yellow" || dir3 == "YELLOW"{
					fmt.Println("You found the treasure! You Win!")
				}

				if dir3 == "blue" || dir3 == "Blue" || dir3 == "BLUE"{
					fmt.Println("You enter a room of beasts. Game Over.")
				}
			}
		}
		

}