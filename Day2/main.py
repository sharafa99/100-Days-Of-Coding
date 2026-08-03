print("Welcome to the tip calculator!")

bill = float(input("What was the total bill? $ "))
percentageTip = int(input("How much tip would you like to give? 10, 12, or 15? "))
numberOfPeople = int(input("How many people to split the bill? "))

valueOfPercentageTip = (percentageTip / 100) * bill

totalBill = bill + valueOfPercentageTip

PayPerEach = round((totalBill / numberOfPeople), 2)

print(f"Each person should pay: {PayPerEach}")
