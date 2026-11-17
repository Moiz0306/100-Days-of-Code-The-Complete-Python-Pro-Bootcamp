import random
#import my_module

# random_integer = random.randint(1, 10)
# print(random_integer)

# random_number_0_to_1 = random.random() * 10
#(the ".random" is the function and the first random is the module)
# print(random_number_0_to_1)
#(from 0 inclusive up to 1 not inclusive)

# random_float = random.uniform(0, 1)
#(uniform = between 0 and 1 (a, b))
# print(random_float)

#print(my_module.greek_letter_pi)

heads_or_tails = random.randint(0, 1)
if heads_or_tails == 0:
    print("Heads")
else:
    print("Tails")