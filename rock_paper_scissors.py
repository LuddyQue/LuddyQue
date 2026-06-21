"""Rock, Paper, Scissors

Play a game of Rock, Paper, Scissors against the computer.

Rules:
    - Rock smashes scissors  -> rock wins
    - Scissors cuts paper     -> scissors wins
    - Paper wraps rock        -> paper wins
    - Matching choices are a tie and the game is replayed.
"""

import random

ROCK = "rock"
PAPER = "paper"
SCISSORS = "scissors"

# Maps the random number (1-3) to the computer's choice.
COMPUTER_CHOICES = {1: ROCK, 2: PAPER, 3: SCISSORS}

# For each choice, the choice it beats.
BEATS = {ROCK: SCISSORS, SCISSORS: PAPER, PAPER: ROCK}


def rps(computer, player):
    """Compare the computer's and player's choices and print the winner.

    Prints one of "Computer wins", "Player wins", or "Tie".
    """
    if computer == player:
        print("Tie")
    elif BEATS[computer] == player:
        print("Computer wins")
    else:
        print("Player wins")


def play_game():
    """Run a single round of Rock, Paper, Scissors, replaying on a tie."""
    while True:
        # Generate the computer's choice but don't reveal it yet.
        computer = COMPUTER_CHOICES[random.randint(1, 3)]

        # Get a valid choice from the player.
        player = input("Enter your choice (rock, paper, or scissors): ").strip().lower()
        while player not in (ROCK, PAPER, SCISSORS):
            player = input("Please enter rock, paper, or scissors: ").strip().lower()

        # Reveal the computer's choice and decide the winner.
        print("The computer chose " + computer + ".")
        rps(computer, player)

        # A tie means the game must be played again.
        if computer == player:
            print("It's a tie, so we play again!")
            continue
        break


if __name__ == "__main__":
    play_game()
