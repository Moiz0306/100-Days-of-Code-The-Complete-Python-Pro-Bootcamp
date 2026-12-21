alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))


# TODO-1: Create a function called 'encrypt()' that takes 'original_text' and 'shift_amount' as 2 inputs.

#def encrypt(original_text, shift_amount):

# TODO-2: Inside the 'encrypt()' function, shift each letter of the 'original_text' forwards in the alphabet
#  by the shift amount and print the encrypted text.

#night 2 (=shift number)

def encrypt(original_text, shift_amount):
    cipher_text = ""

    for letter in original_text:
        shifted_position = alphabet.index(letter) + shift_amount #13 -> 15 (letter n of night is at 13th place)
        cipher_text += alphabet[shifted_position]   #the first letter is p if you add 2 as shift number for the letter n
        #the variable cipher_text is typed later on after
    print(f"Here is the encoded result: {cipher_text}")

# TODO-3: Call the 'encrypt()' function and pass in the user inputs. You should be able to test the code and encrypt a
#  message.

encrypt(text, shift)

fruits = ["Apple", "Pear", "Orange"]   #(apple=0,pear=1,orange=2)
fruits.index("Pear") #1

# TODO-4: What happens if you try to shift the letter 'z' forwards by 9? Can you fix the code?

def encrypt(original_text, shift_amount):
    cipher_text = ""

    for letter in original_text:
        shifted_position = alphabet.index(letter) + shift_amount #13 -> 15 (letter n of night is at 13th place)

        shifted_position %= len(alphabet) #TODO-4 where the remainder will always be in the range of 0-25 letters of the alphabet and is preventing the problem where it's hard to add any shift number to the letter z.

        cipher_text += alphabet[shifted_position]   #the first letter is p if you add 2 as shift number for the letter n
        #the variable cipher_text is typed later on after
    print(f"Here is the encoded result: {cipher_text}")
