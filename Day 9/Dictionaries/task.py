programming_dictionary = {
    "Bug": "An error in a program that prevents the program from running as expected.",
    "Function": "A piece of code that you can easily call over and over again.",
    "Loop": "Something that happens over again.",
}

# Now if you remove the "" of a key for example you just type only bug in the square brackets in the code underneath, it will give error because it thinks it is a variable (bug = ...), but if you write an integer as a key in the dictionary and place the same dictionary key in the square brackets below it will be right.

#print(programming_dictionary["Function"])

programming_dictionary["Loop"] = "Something that happens over again."
#print(programming_dictionary)

empty_dictionary = {}

# This code above is used to clear out the dictionary from before, now if you call out programming_dictionary again down below with empty '{}' it will be empty (see below).

#programming_dictionary = {}
#print(programming_dictionary)

# Edit an item in a dictionary
programming_dictionary["Bug"] = "A moth in your computer."
#print(programming_dictionary["Bug"])

# Loop through a dictionary
for key in programming_dictionary:  #here it prints out the keys so instead of 'words' you can use the word key
    print(key)
    print(programming_dictionary[key])  #so now I just changed it from word to key and that's why it worked and the here it printed the value (meaning) of the keys (the words in the dictionary)