import random

print("🎲 Welcome to Dice Game (Player vs Computer)")

while True:
    input("\nPress Enter to roll the dice...")

    player = random.randint(1, 6)
    computer = random.randint(1, 6)

    print("You rolled:", player)
    print("Computer rolled:", computer)

    if player > computer:
        print("🎉 You Win!")
    elif player < computer:
        print("💻 Computer Wins!")
    else:
        print("🤝 It's a Draw!")

    choice = input("\nDo you want to play again? (yes/no): ").lower()
    if choice != "yes":
        print("Thanks for playing!")
        break
