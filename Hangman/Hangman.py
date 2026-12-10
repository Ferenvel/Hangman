from display_board import display_board

def display_word(word: str, correct_guesses=[]):
    for letter in word:
        if letter in correct_guesses:
            print(f"{letter.upper()} ", end="")
        else:
            print(f"_ ", end="")
    print()
    print()

def extract_words(filename, output_file=None, should_output=False):
    try:
        legal_words = []
        with open(filename, "r") as f:
            reader = f.readlines()
            for line in reader:
                word = ""
                for letter in line:
                    if letter == "(" or letter == " ":
                        break
                    if letter.isalpha():
                        word += letter.upper()

                word.strip()
                if should_output:
                    word += "\n"
                legal_words.append(word)

        if should_output:
            with open(output_file, "w") as o:
                for line in legal_words:
                    o.writelines(line)
        
        return legal_words

    except FileNotFoundError:
        print(f"Error: {filename} does not exist.")
        return -1

def get_secret_word(word_list): 
    while True: 
        secret_word = input("Enter secret word: ").upper()
        if secret_word.isalpha() and secret_word in word_list:
            return secret_word.upper() 
        else:
            print("Invalid secret word.")

def get_guess(wrong_guesses=[], correct_guesses=[]):
    while True:
        guess = input("Enter your guess: ")
        if guess.isalpha():
            if len(guess) == 1:
                if guess not in wrong_guesses and guess not in correct_guesses:
                    return guess.upper()
                else:
                    print("Guess already guessed.")
            else:
                print("Guess has to be one(1) letter.")
        else:
            print("Guess has to be a letter in the alphabet.")

def guesses(secret_word, guess,wrong_guesses=[], correct_guesses=[], wrong_count=0):    
    if guess in secret_word:
        correct_guesses.append(guess)
    else:
        wrong_count += 1
        wrong_guesses.append(guess)
    return ({"Wrong": wrong_guesses, "Correct": correct_guesses}, wrong_count)



def main():
    word_list = extract_words("legal_words.txt")
    secret_word = get_secret_word(word_list)

    display_board(0)
    display_word(secret_word)
    guess = get_guess()
    guess_dict, count = guesses(secret_word, guess)
    rounds = 7

    while count != rounds:
        display_board(count)
        display_word(secret_word, guess_dict["Correct"])
        guess = get_guess(guess_dict["Wrong"], guess_dict["Correct"])
        guess_dict, count = guesses(secret_word, guess, guess_dict["Wrong"], guess_dict["Correct"], count)

        if len(guess_dict["Correct"]) == len(secret_word):
            print("You Win!")
            return

    display_board(7)


main()