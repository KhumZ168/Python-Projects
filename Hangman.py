import random

print("\nWELCOME TO HANGMAN\nPlease try to guess the word: Fruits Edition\n*ENTER ONE LETTER AT A TIME\n")
Hangman = [
    (
        "   o   ",
        "       ",
        "       "
    ),
    (
        "   o   ",
        "   |   ",
        "       "
    ),
    (
        "   o   ",
        "  /|   ",
        "       "
    ),
    (
        "   o   ",
        "  /|\\  ",
        "       "
    ),
    (
        "   o   ",
        "  /|\\  ",
        "  /    "
    ),
    (
        "   o   ",
        "  /|\\  ",
        "  / \\  "
    )
]

Fruits = ["apple", "banana", "orange", "grape", "mango"]
         
#Game Loop
while True:
    Word = random.choice(Fruits)

    letters = []
    for l in Word:
        letters.append("_")
    print(" ".join(letters))
    Count = 0
    running = True
    while running:
        usr = input("\nGUESS THE WORD: ")
#multiple letter check
        if len(usr) != 1:
             print("\n Please enter one letter at a time")
             continue
#repeates a letter check
        if usr in letters:
             print("\n You already guessed that letter try again")
             continue
#check case sensitivity
        if usr.isupper():
            print("\n Must be lower case")
            continue
#Check if usr input is correct
        if usr in Word:
            for i in range(len(Word)):
                 if Word[i] == usr:
                       letters[i] = usr
                       print(" ".join(letters))
#Checks if user input is wrong               
        else:
            print("\n".join(Hangman[Count]))
            print(" ".join(letters))
            Count += 1
#Lose condition
        if Count == 6 and "_" in letters:
            print("SORRY YOU LOSE :( \n")
            print(f"THE WORD WAS: {Word}")
            running = False
            break
#Win condition
        elif "_" not in letters:
            print("\n YAY YOU WON!!! :) ")
            running = False
#try again
#if running == False:
    restart = input("WOULD YOU LIKE TO PLAY AGAIN Y/N : ").strip().upper()
    if restart != "Y":
          print("thanks for playing!")
          break
       