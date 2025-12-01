import random
from hangman_art import stages
from hangman_words import word_list


chosen_word = random.choice(word_list)

display = []
for _ in chosen_word:
    display.append("_")

lives = len(stages) - 1

while "_" in display:
    guess = input("Guess a letter: ").lower()
    if guess in display:
        print("You've already guessed that letter. Try again.")
        continue

    if guess not in chosen_word:
        lives -= 1
        print(stages[lives])
        if lives == 0:
            print("You've run out of lives. The word was:", chosen_word)
            break
    else:
        for i in range(len(chosen_word)):
            letter = chosen_word[i]
            if letter == guess:
                display[i] = letter

    print(display)

if lives > 0:
    print("Congratulations! You've guessed the word:", chosen_word)
