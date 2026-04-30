import random

COLORS = ["R", "B", "Y", "G", "W", "P"]
TRIES = 10
CODE_LENGTH = 4


def generate_code():
    return [random.choice(COLORS) for _ in range(CODE_LENGTH)]


def get_guess():
    while True:
        guess = input(f"Enter your guess ({CODE_LENGTH} colors, space separated): ").upper().split()

        if len(guess) != CODE_LENGTH:
            print(f"You must enter exactly {CODE_LENGTH} colors.")
            continue

        if not all(color in COLORS for color in guess):
            print(f"Invalid colors. Use only: {', '.join(COLORS)}")
            continue

        return guess


def check_guess(guess, code):
    color_counts = {}
    correct_pos = 0
    wrong_pos = 0

    for color in code:
        color_counts[color] = color_counts.get(color, 0) + 1

    for i in range(CODE_LENGTH):
        if guess[i] == code[i]:
            correct_pos += 1
            color_counts[guess[i]] -= 1

    for i in range(CODE_LENGTH):
        if guess[i] != code[i] and color_counts.get(guess[i], 0) > 0:
            wrong_pos += 1
            color_counts[guess[i]] -= 1

    return correct_pos, wrong_pos


def game():
    print("Welcome to Mastermind!")
    print(f"Guess the {CODE_LENGTH}-color code. You have {TRIES} tries.")
    print("Valid colors:", ", ".join(COLORS))

    code = generate_code()

    for attempt in range(1, TRIES + 1):
        print(f"\nAttempt {attempt}/{TRIES}")
        guess = get_guess()

        correct, wrong = check_guess(guess, code)

        if correct == CODE_LENGTH:
            print(f"You guessed the code in {attempt} tries!")
            return

        print(f"Correct position: {correct} | Wrong position: {wrong}")

    print("\nOut of tries! The correct code was:", " ".join(code))


if __name__ == "__main__":
    game()