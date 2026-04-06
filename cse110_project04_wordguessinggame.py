# Word Guessing Game
# For creativity, made a list of words and randomly picked one of them for the secret word.

import random

print("\nWelcome to the word guessing game!\n")

word_bank = ["bolt", "sword", "select", "element"]
# randrange() returns 1 number from a list. Use len(list) to get an index of list.
one_index = random.randrange(len(word_bank))
#print(f"This is the randomly selected index: {one_index}")
#print(word_bank[one_index])

word = word_bank[one_index]
#word = "select" # needs/should be all lowercase.

# to keep count how many guesses
guess_count = []

# list of word's letters to check against guess's letters
word_list = []
for letterw in word.lower():
    word_list.append(letterw)
# print initial hint
print("Your hint is:", end="")
initial_hint_repeat = 0
while initial_hint_repeat < len(word):
    print(" ", end="")
    print("_", end="")
    initial_hint_repeat = initial_hint_repeat + 1

print(" (The number of underscores equals the number of letters in the secret word.)\n\
\nFor the following hints, if a letter is lowercase, that letter is in the secret word.\n\
If the letter is uppercase, that letter is in the secret word and in that exact spot.")

print()
guess = input("What is your guess? ")

# check guess length with word length. If not, print and guess again. If equal, show hint.
repeat_guess = True

while repeat_guess:
    if len(guess) != len(word):
        guess_count.append(guess)
        print("Sorry, the guess must have the same number of letters as the secret word.\n")
        guess = input("What is your guess? ")
    elif len(guess) == len(word):
        if guess.lower() == word.lower():
            guess_count.append(guess)
            print("\nCongratulations! You guessed it!")
            print(f"It took you {len(guess_count)} guesses.")
            repeat_guess = False
        elif guess.lower() != word.lower():
            guess_count.append(guess)
            # giving hint start
            print(f"Your hint is:", end="")
            # if's to check for guess letter(s) in word list and then print appropriate letter or underscore in hint.
            counter_index = 0
            for letterg in guess.lower():
                if letterg not in word_list:
                    print(" ", end="")
                    print("_", end="")
                    counter_index = counter_index + 1
                elif letterg in word_list:
                    # compare the letters at that index. Like have a counter variable 
                    # and put the variable in guess[variable] and word [variable]
                    if guess[counter_index].lower() == word[counter_index].lower():
                        print(" ", end="")
                        print(letterg.upper(), end="")
                        counter_index = counter_index + 1
                    elif guess[counter_index].lower() != word[counter_index].lower():
                        print(" ", end="")
                        print(letterg.lower(), end="")
                        counter_index = counter_index + 1
            counter_index = 0
            print()
            guess = input("What is your guess? ")

