#Hangman game in python for codeAlpha internship task one

import random
word=["python","coding","google","hangman","robot"]

word=random.choice(word)

guesses_letters=[]

wrong_guesses=0
max_attempt=6
print("welcome to our hangman game")

print("you can guess the letters word by word")

print("you have 6 wrong attemts only")

while wrong_guesses<max_attempt:
     display=""
     for letter in word:

        if letter in guesses_letters:

            display+=letter
        
        else:
            display+="_"
     print("word:",display)

     if "_" not in display:

        print("you won")

        print("word was",word)

        break

    guess=input("enter a letter:").lower()

    if len(guess)!=1 or not guess.isalpha():

        print("enter only one valid letter")

    if guess in guesses_letters:

        print("already gueesd")

        continue
    
guesses_letters.append(guess)

    if guess in word:

        print("correct guess")

    else:

        wrong_guesses+=1
        print("wrong guess")

        print("attempt left",max_attempt-wrong_guesses)

if wrong_guesses==max_attempt:

        print("game over")

        print("word was",word)
    