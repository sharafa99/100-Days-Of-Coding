package main

import "fmt"

func main() {
	bill := float64(0)
	percentageTip := 0
	numberOfPeople := 0

	fmt.Println("Welcome to the tip calculator!")

	fmt.Print("What was the total bill? $ ")
	fmt.Scan(&bill)

	fmt.Print("How much tip would you like to give? 10, 12, or 15? ")
	fmt.Scan(&percentageTip)

	fmt.Print("How many people to split the bill? ")
	fmt.Scan(&numberOfPeople)

	valueOfPercentageTip := (float64(percentageTip) / float64(100)) * float64(bill)

	totalBill := bill + valueOfPercentageTip

	PayPerEach := totalBill / float64(numberOfPeople)

	fmt.Printf("Each person should pay: %.2f\n", PayPerEach)
}
