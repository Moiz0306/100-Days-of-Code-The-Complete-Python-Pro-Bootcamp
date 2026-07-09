print("Welcome to the tip calculator.")
bill = float(input("What was the total bill? €"))
tip = int(input("What percentage tip do you want to give? 10, 12, or 15? "))
split = int(input("How many people to split the bill? "))
payment = (bill + bill * tip / 100) / split
final_payment = round(payment, 2)
print(f"Each person should pay: €{final_payment}")