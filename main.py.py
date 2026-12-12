import random


# Game settings
game = ["stone", "paper", "scissors"]
wins = {
    "stone": "scissors",
    "paper": "stone",
    "scissors": "paper"
}

# Scores
pc_score = 0
you_score = 0

# Game history
pc_show = []
you_show = []

# Winning score
winning_score = 3

print("=" * 35)
print("       ROCK PAPER SCISSORS")
print("=" * 35)

while True:

    print("\nChoose from the available options:")
    print("Options: stone, paper, scissors")
    print("Type 'exit' to quit the game.")
    print("-" * 35)

    you = input("Please make a selection: ").strip().lower()

    # Exit the game
    if you == "exit":
        print("\nGame terminated!")
        break

    # Validate user input
    if you not in game:
        print("Invalid selection! Please try again.")
        continue

    # Computer selection
    pc = random.choice(game)

    # Save game history
    you_show.append(you)
    pc_show.append(pc)

    print(f"\nYou chose: {you}")
    print(f"Computer chose: {pc}")

    # Determine the winner
    if you == pc:
        print("It's a tie!")

    elif wins[you] == pc:
        print("Well done! You won this round.")
        you_score += 1

    else:
        print("Computer won this round. Try again!")
        pc_score += 1

    # Display current scores
    print("-" * 35)
    print(f"Your score: {you_score}")
    print(f"Computer score: {pc_score}")
    print("-" * 35)

    # Check final result
    if you_score >= winning_score or pc_score >= winning_score:

        print("\n" + "=" * 35)

        if you_score >= winning_score:
            print("Congratulations! YOU ARE THE WINNER!")
        else:
            print("GAME OVER! COMPUTER WON!")

        print("\nFinal Score:")
        print(f"Your score: {you_score}")
        print(f"Computer score: {pc_score}")

        # Display game history
        print("\nGame History:")
        print(f"Computer: {pc_show}")
        print(f"You: {you_show}")

        print("=" * 35)
        break


print("\nThanks for playing!")