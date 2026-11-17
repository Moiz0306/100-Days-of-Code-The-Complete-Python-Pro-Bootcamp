print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
        print("The price will be $5 for a kid.")
        bill = 5
    elif age <= 18:
        print("The price will be $7 for youth.")
        bill = 7
    else:
        print("The price will be $12 for an adult.")
        bill = 12

        wants_photo = input("Would you like to have a photo taken? Type y for Yes or n for No.")
        if wants_photo == "y":
            bill += 3

        print(f"Your final bill is ${bill}.")
else:
    print("Sorry, you have to grow taller before you can ride this.")
