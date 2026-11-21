import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# Easy Level
#password = ""     #this starts out as an empty string

#for char in range(0, nr_letters):  #if you don't do +1, then the last number won't get included
    # 1 - 4
    #password += random.choice(letters)

#for char in range(0, nr_symbols):   #you can also get rid of +1 and replace the first starting range with 0
    #password += random.choice(symbols)

#for char in range(0, nr_numbers):
    #password += random.choice(numbers)

#print(password)

# difference between the easy and hard is that in the hard part you will have to change the order of all the characters in a password so that it will be difficult for a hacker

# Hard Level
password_list = []

for char in range(0, nr_letters):
    password_list.append(random.choice(letters))


for char in range(0, nr_symbols):
    password_list.append(random.choice(symbols))

for char in range(0, nr_numbers):
    password_list.append(random.choice(numbers))

print(password_list)
random.shuffle(password_list)
print(password_list)

password = ""                       #hard part of the code to revise
for char in password_list:
    password += char

print(f"Your password can be: {password}")