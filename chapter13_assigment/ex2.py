import random
def main():
    secret = random.randint(1, 100)
    valid_guesses = 0
    invalid_guesses = 0
    prompt = "Try to guess my number: "

    print("I'm thinking of a number from 1 to 100")

    while True:
        raw_guess = input(prompt).strip()

        try:
            guess = int(raw_guess)
        except ValueError:
            invalid_guesses += 1
            prompt = f"{raw_guess} is not a valid guess - please guess again: "
            continue

        if guess < 1 or guess > 100:
            invalid_guesses += 1
            prompt = f"{raw_guess} is not a valid guess - please guess again: "
            continue

        valid_guesses += 1

        if guess < secret:
            prompt = f"{guess} is too low - please guess again: "
        elif guess > secret:
            prompt = f"{guess} is too high - please guess again: "
        else:
            guess_word = "guess" if valid_guesses == 1 else "guesses"
            message = f"{guess} is correct!  You guessed my number in {valid_guesses} {guess_word}"

            if invalid_guesses > 0:
                invalid_word = "guess" if invalid_guesses == 1 else "guesses"
                message += f" and made {invalid_guesses} invalid {invalid_word}"

            print(f"{message}.")
            break

if __name__== "__main__":
    main()