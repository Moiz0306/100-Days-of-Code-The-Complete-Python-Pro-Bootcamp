from art import logo
print(logo)

# TODO-1: Ask the user for input
#name = input("Hello what is your name? ")
#price = int(input("How much do you want to bid? $"))

#bids = {}  #you have to put it in empty brackets to save it and put the further code in todo-2

# TODO-2: Save data into dictionary {name: price} #(name=key, price=value)
#bids[name] = price

# TODO-4: Compare bids in dictionary
def find_highest_bidder(bidding_dictionary):     #the bidding_dictionary is a parameter that you can pass you want here
    winner = ""
    highest_bid = 0

    max(bidding_dictionary)

    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print(f"The winner is {winner} with a bid of ${highest_bid}.")   #this part of the print code needs to be placed in the def function

# TODO-3: Whether if new bids need to be added
bids = {}

#from here you have to clear out the screen and repeat the code used in the beginning
continue_bidding = True
while continue_bidding:
    name = input("Hello what is your name? ")
    price = int(input("How much do you want to bid? $"))
    bids[name] = price
    perhaps_continue = input("Are there other bidders? 'yes' or 'no'. ").lower()   #comparing it with an if statement will always be in a lowercase
    if perhaps_continue == 'no':
        continue_bidding = False
        find_highest_bidder(bids)
    elif perhaps_continue == 'yes':
        print("\n" * 1)  # this is to clear out the screen and the number integer "1" is more than enough for me