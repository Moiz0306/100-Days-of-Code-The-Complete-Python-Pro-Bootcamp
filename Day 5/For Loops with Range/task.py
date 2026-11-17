# Range Function with For Loop

for number in range(1, 11, 3): #the 3 represents how much it jumps
    print(number)

print("\n") #(just a gap between the previous and next example)

total = 0  #this is an accumulator
for number in range(1, 101):  #you put 101 in the range otherwise 100 won't appear
    total += number
print(total)


#The idea of this exercise is comparable with summing 1,2,3,...up to 98,99,100 all together