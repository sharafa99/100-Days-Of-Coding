package main

import "fmt"

func main(){
	cityName := ""
	petName := ""

	fmt.Println("Welcome to the Band Name Generator")

	fmt.Println("What's the name of the city you grew up in?")
	fmt.Scan(&cityName)

	fmt.Println("What is your pet name?")
	fmt.Scan(&petName)

	fmt.Println("Your band name could be" + cityName + " " + petName)
}