def display_word(word: str, guessed_letters: list):
    for letter in word:
        if letter in guessed_letters:
            print(f"{letter.upper()} ", newline="")
        else:
            print(f"_ ", newline="")

def extract_words(filename, output_file):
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
                word += "\n"
                legal_words.append(word)

        with open(output_file, "w") as o:
            for line in legal_words:
                o.writelines(line)

    except FileNotFoundError:
        print(f"Error: {filename} does not exist.")
        return -1

def get_secret_word(): 
    while True: 
        secret_word = input("Enter secret word: ") 
        with open("legal_words.txt", "r") as f: 
            read = f.read()
            if secret_word.isalpha() and secret_word in read:
                return secret_word.upper() 

def get_guess(secret_word):
    wrong_guessed = []
    correct_guessed = []
    while True:
        guess = input("Enter your guess: ")
        if guess.isalpha():
            if len(guess) == 1:
                wrong_guessed.append(guess)