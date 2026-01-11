import random

def play_password_game():
    word_bank = {
        "Space": ["moon", "star", "planet", "galaxy", "comet"],
        "Fruit": ["apple", "mango", "berry", "grape", "lemon"],
        "Animal": ["tiger", "eagle", "shark", "panda", "zebra"],
        "Color": ["blue", "cyan", "green", "hazel", "white"],
        "Race": ["american","african-american", "asian", "indian", "chinese", "japanese", "korean"]
    }

    max_attempts = 5
    attempts = max_attempts

    print("-----Password Guesser-----")
    user_choice = input("Choose your Difficulty(Easy or Hard): ")
    if user_choice == "Easy":
        theme = random.choice(list(word_bank.keys()))
        secret_word = random.choice(word_bank[theme])
        secret_number = str(random.randrange(0, 10))
        password = secret_word + secret_number
        print(f"I have generated a password containing a WORD and a NUMBER (0-9).")
    else:
        theme = random.choice(list(word_bank.keys()))
        secret_word = random.choice(word_bank[theme])
        secret_number = str(random.randrange(0, 100))
        password = secret_word + secret_number
        print(f"I have generated a password containing a WORD and a NUMBER (0-100).")

    print(f"Example format: word5")
    print("You have 5 tries.\n")

    while attempts > 0:

        hearts = "♥" * attempts
        empty = "-" * (max_attempts - attempts)
        print(f"Life: [{hearts}{empty}] ({attempts} tries left)")

        guess = input(f"Enter guess: ").lower().strip()

        if guess == password:
            print(f"\n[ACCESS GRANTED] Correct! The password was: {password}")
            return

        else:
            attempts -= 1
            if attempts > 0:
                if user_choice == "Hard":
                    print("[ACCESS DENIED] Incorrect.")
                    print("-------------------")
                else:
                    print("[ACCESS DENIED] Incorrect.")
                    print("--- SYSTEM HINT ---")
                    if attempts == 4:
                        print(f"Hint: The category is {theme}.")
                    elif attempts == 3:
                        print(f"Hint: The word starts with '{secret_word[0]}'.")
                    elif attempts == 2:
                        print(f"Hint: The word is {len(secret_word)} letters long.")
                    elif attempts == 1:
                        print(f"Hint: The number at the end is {secret_number}.")
                    print("-------------------")

    print(f"\n[ACCESS DENIED] Correct! The password was: {password}")

if __name__ == "__main__":
    play_password_game()

