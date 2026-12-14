"""
Rock, Paper, Scissors — Procedural Implementation

A command-line implementation of Rock, Paper, Scissors
using a function-based programming approach.

The game demonstrates:
    - Function-based program organization
    - Dictionaries and conditional statements
    - Random number generation
    - User input and validation
    - Repeated game execution

The player competes against the computer until
they decide to quit the game.
"""

import random


def get_user_choice() -> str:
    """
    Prompt the user to select rock, paper, or scissors.

    Returns
    -------
    str
        The corresponding choice: 'rock', 'paper',
        or 'scissors'.
    """

    # Display the available choices.
    print("\n1. Rock \n2.Paper. \n3.Scissors")

    user_choice: int = int(input('Enter your choice: '))

    # Ensure that the selected number is between 1 and 3.
    while user_choice < 1 or user_choice > 3:
        user_choice = int(input('Enter a vaalid choice: '))

    # Map numerical choices to their corresponding strings.
    items: dict[int, str] = {
        1: 'rock',
        2: 'paper',
        3: 'scissors'
    }

    return items[user_choice]


def get_computer_choice() -> str:
    """
    Randomly generate the computer's choice.

    Returns
    -------
    str
        A randomly selected choice: 'rock', 'paper',
        or 'scissors'.
    """

    # Generate a random integer between 1 and 3.
    computer_choice: int = random.randint(1, 3)

    items: dict[int, str] = {
        1: 'rock',
        2: 'paper',
        3: 'scissors'
    }

    return items[computer_choice]


def determine_winner(
    user_choice: str,
    computer_choice: str
) -> str:
    """
    Determine the winner of a single game round.

    Parameters
    ----------
    user_choice : str
        The choice made by the user.

    computer_choice : str
        The randomly generated computer choice.

    Returns
    -------
    str
        A message indicating whether the user wins,
        the computer wins, or the round ends in a tie.
    """

    # Map each choice to the choice it defeats.
    winners: dict[str, str] = {
        'rock': 'scissors',
        'scissors': 'paper',
        'paper': 'rock'
    }

    # Check whether both participants made the same choice.
    if user_choice == computer_choice:
        return " It's a tie!"

    # Check whether the user's choice defeats the computer.
    elif winners[user_choice] == computer_choice:
        return 'User wins'

    else:
        return 'Computer wins'


def play() -> None:
    """
    Execute a single round of Rock, Paper, Scissors.

    Obtain the user's and computer's choices,
    determine the winner, and display the result.
    """

    user_choice: str = get_user_choice()
    computer_choice: str = get_computer_choice()

    print('User chose:', user_choice)
    print('Computer chose:', computer_choice)
    print(determine_winner(user_choice, computer_choice))


# Execute the game only when this file is run directly.
if __name__ == '__main__':

    # Repeat the game until the user decides to quit.
    while True:
        play()

        continue_game: str = input(
            'Enter any key to play again, or q to quit: '
        )

        if continue_game.lower().strip() == 'q':
            break