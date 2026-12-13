"""
Rock, Paper, Scissors Game

A command-line game in which a player competes against
the computer using randomly generated computer choices.
"""

import random


class RockPaperScissors:
    """Represent a Rock, Paper, Scissors game."""

    def __init__(self, name: str) -> None:
        """Initialize the game with the player's name."""

        self.player_name: str = name
        self.choices: list[str] = ['rock', 'paper', 'scissors']

    def get_player_choice(self) -> str:
        """Ask the player for a choice and validate the input."""

        user_choice = input(
            f'Enter a choice from {self.choices}: '
        )

        # Normalize the player's input.
        user_choice = user_choice.lower().strip()

        if user_choice in self.choices:
            return user_choice

        # Ask again if the player's choice is invalid.
        print(f'Invalid choice. You must select from {self.choices}')

        return self.get_player_choice()

    def get_computer_choice(self) -> str:
        """Randomly select a choice for the computer."""

        return random.choice(self.choices)

    def decide_winner(
        self,
        user_choice: str,
        computer_choice: str
    ) -> str:
        """Determine the winner based on the rules of the game."""

        # Check whether both players made the same choice.
        if user_choice == computer_choice:
            return "It's a tie!"

        # Define all possible winning combinations for the player.
        win_combinations: list[tuple[str, str]] = [
            ('rock', 'scissors'),
            ('paper', 'rock'),
            ('scissors', 'paper')
        ]

        # Check whether the player has a winning combination.
        for win_comb in win_combinations:
            if (
                user_choice == win_comb[0]
                and computer_choice == win_comb[1]
            ):
                return 'Congratulations! You won!'

        return 'Oh no! The computer won!'

    def play(self) -> None:
        """Play one round and display the result."""

        user_choice = self.get_player_choice()
        computer_choice = self.get_computer_choice()

        print(f'Computer choice: {computer_choice}')

        result = self.decide_winner(user_choice, computer_choice)

        print(result)


# Run the game only when this file is executed directly.
if __name__ == '__main__':

    game = RockPaperScissors('Ali')

    # Continue playing until the player decides to quit.
    while True:

        game.play()

        continue_game = input(
            'Enter any key to play again, or q to quit: '
        )

        if continue_game.lower().strip() == 'q':
            break