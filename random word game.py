# import random
# word = ["lovepreet", "Tharki", "bander"]
# random_word = random .choice(word)
# print(random_word) 
# scrambling = list(random_word)
# random.shuffle(scrambling)

# shuffled_word = " ".join(scrambling)

# print("Gusseing the number :")
# print("shuffled word is : ", shuffled_word)
# gusse = input("write the corrcest word :")

# if gusse == random_word:
#     print("Correct")
# print("false ! , correct word is :", random_word)

# ------------------------------------------------------------------------------
def simple_encrypt(message, key):
    encrypted = ""
    for char in message:
        encrypted += chr(ord(char) + key)
    return encrypted   # return instead of printing


def simple_decrypt(encrypted, key):
    decrypted = ""
    for char in encrypted:
        decrypted += chr(ord(char) - key)
    return decrypted   # return instead of printing


msg = input("Enter the message: ")
key = 3

print("1. Encryption\n2. Decryption")
choice = int(input("Select any one option: "))

def switch_case(choice):
    switch = {
        1: lambda: print("Encrypted:", simple_encrypt(msg, key)),
        2: lambda: print("Decrypted:", simple_decrypt(msg, key))
    }
    return switch.get(choice, lambda: print("Invalid choice"))()

# Run the switch
switch_case(choice)

