print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Tickets for children cost $5.")
    elif age <= 18:
        bill = 7
        print("Youth tickets cost $7.")
    else:
        bill = 12
        print("Tickets for adults cost $12")

    wants_photo = input("Do you want to have a photo taken? Type y for Yes and n for No. ")
    if wants_photo == "y":
        #It adds $3 to their bill
        bill += 3

        print(f"Your bill is ${bill}")
else:
    print("Sorry you cannot ride the rollercoaster.")
