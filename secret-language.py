# Secret language translator
# rules are:
# coding rules:
#     1. if a word contains atleast 3 letters, remove the first letter and add it to the end of the word, then add random 3 letters to the end and starting of the word.
#
#     2. else:
#         simply reverse the word.
#
# Decoding rules:
#     1. if a word contains less than 3 letters, reverse the word.
#
#     2. else:
#         remove the random 3 letters from the start and end of the word, then remove the last letter and add it to the start of the word.

import random
import string

def encoding():
    str1 = input("enter the string: ")
    li = []
    words = str1.split(" ")
    for i in range(0,len(words)):
        new_word = words[i]
        number_Of_Words = new_word.split()

        if len(number_Of_Words[0])<=3:
            rev_word = new_word[::-1]
            req_word = ''.join(rev_word)
            li.append(req_word)

        else:
            list1 = []
            new_word = number_Of_Words[0][1:len(number_Of_Words[0])]
            first_word = number_Of_Words[0][0:1]
            list1.append(new_word)
            list1.append(first_word)
            # a = random.choice(string.ascii_lowercase)
            for j in range(3):
                a = random.choice(string.ascii_lowercase)
                list1.insert(0,a)
                list1.append(a)

            large_word = "".join(list1)
            li.append(large_word)

    our_word = ' '.join(li)
    print(our_word)

def decoding():
    str1 = input("enter the string: ")
    li = []
    words = str1.split(" ")
    for i in range(0,len(words)):
        new_word = words[i]
        number_Of_Words = new_word.split()

        if len(number_Of_Words[0]) <= 3:
            rev_word = new_word[::-1]
            req_word = ''.join(rev_word)
            li.append(req_word)

        else:
            li2 = []
            new_word = number_Of_Words[0][3:-3]
            first_word = new_word[-1]
            orignal_word = new_word[0:-1]
            li2.append(first_word)
            li2.append(orignal_word)
            needed_word = "".join(li2)
            li.append(needed_word)

    our_word = ' '.join(li)
    print(our_word)

while True:
    print("Enter the your choice: \nEncoding / Decoding / Quit")
    user_input = input("=> ")
    choice = user_input.lower()
    
    if choice == "encoding":
        encoding()

    elif choice == "decoding":
        decoding()

    elif choice == "quit":
        print("Exit the program")
        break
    else:
        print("Invalid choice. Please try again.")