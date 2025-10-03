import random
import time

def generating_number () -> str:
    """
    Generates a random 4-digit number with unique digits.
    The number cannot start with zero.

    Returns:
        str: Randomly generated number
    """
    while True:
        digits = list("0123456789")
        random.shuffle(digits) 
        if digits[0] != "0": 
            return "".join(digits[:4])
        
def correct_number() -> str:
    """
    Reads and validates the user's input.
    Checks for:
        - Exactly 4 digits
        - All digits
        - First digit not zero
        - Unique digits

    Returns:
        str: Validated user input
    """
    while True:
        line = "-"*47
        num = input(">>> ")
        if len(num) != 4:
            print(f"{line}\nInput {num} does not have 4 digits.")
            continue
        elif not num.isdigit():
            print(f"{line}\nInput {num} contains something that is not digits.")
            continue
        elif num[0] == "0":
            print(f"{line}\nInput {num} must not start with zero.")
            continue
        elif len(set(num)) != 4:
            print(f"{line}\nInput {num} must have unique digits.")
            continue
        else:
            break
    return num

def compare_numbers(g_number: str, i_number: str) -> list[int]:
    """
    Compares the generated number with user input.
    Counts bulls (correct digit + position) and cows (correct digit, wrong position).

    Args:
        g_number (str): Generated number
        i_number (str): User's guess

    Returns:
        list[int]: [bulls, cows]
    """
    bull = 0
    for x in range(0, 4):
        if g_number[x] == i_number[x]:
            bull += 1
    cow = len(set( g_number) & set( i_number)) - bull
    return [bull, cow]

def single_game() -> tuple[int, float]:
    """
    Plays a single game of Bulls & Cows.

    The function generates a random number and repeatedly prompts the user
    to guess it, providing feedback in terms of bulls and cows until guessed.

    Returns:
        Tuple[int, float]: Number of guesses and time taken (seconds).
    """
    line = "-"*47
    generated_number = generating_number()
    bulls = 0
    count = 0
    start = time.time()
    while bulls != 4:
        input_number = correct_number()
        results = compare_numbers(generated_number, input_number)
        bulls = results[0]
        count += 1            
        w_bull = "bull" if results[0] == 1 else "bulls"
        w_cow = "cow" if results[1] == 1 else "cows"
        print(f"{results[0]} {w_bull}, {results[1]} {w_cow}\n{line}")
    end = time.time()
    dif = round(end - start, 2)
    return count, dif

def game ():
    """
    Main loop to run the Bulls & Cows game multiple times.

    Keeps track of statistics:
        - Number of guesses per game
        - Time taken per game
        - Best score (fewest guesses)
        - Best time (fastest guess)

    User can stop the game by typing 'end'.
    """
    line = "-"*47
    count_guesses = list()
    times = list()
    while True:
        if len(times) == 0:
            print(f"""
Hi there!
{line}
I've generated a random 4 digit number for you.
Let's play a bulls and cows game.
{line}
Enter a number:
{line}""")
        else:
            print(f"{line}\nEnter a number:\n{line}")
        result = single_game()
        count = result[0]
        dif = result[1]
        print(f"""
Correct, you've guessed the right number in {count} guesses!
Your time is {dif} s.
{line}
That's amazing!""")
        if len (count_guesses) == 0:
            count_guesses.append(count)
            times.append(dif)
        elif count == 1:
            print(f"Do you understand my thoughts? Your result is impressive.")
        elif count < min(count_guesses):
            print(f"New record! Fewest guesses: {count}")
        if dif < min(times):
            print(f"New record! Fastest time: {dif}s")
        times.append(dif)
        count_guesses.append(count)
        print(line)
        if input("If you want to end the game, write END, press enter to continue: ").lower() == "end":
            print(f"{line}\nGame over. Bye.\n{line}")
            break
game()