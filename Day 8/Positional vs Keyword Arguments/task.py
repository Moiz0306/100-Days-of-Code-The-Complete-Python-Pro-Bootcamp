# Functions with input

# def greet_with_name(name):
#    print(f"Hello {name}")
#    print(f"How do you do {name}?")


# greet_with_name("Jack Bauer")

# Functions with more than 1 input
def greet_with_name(name, location):
    print(f"Hello, {name}. How's it like to be on {location}")

greet_with_name("Steve", "Titan")

#greet_with_name("Titan", "Steve")   #This messes up the order

greet_with_name(location = "Titan", name = "Steve")